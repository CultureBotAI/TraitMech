#!/usr/bin/env python3
"""Resolve and verify every UniProt accession used by a causal graph.

Generic causal-node ``grounding`` values must never be UniProtKB instances,
regardless of node type. Organism-specific accessions belong in
``protein_examples``, where their declared taxon, entry status, proteome, and
version metadata can be checked against the UniProt REST API.

Output: ``reports/uniprot_grounding_audit.tsv``, one row per use. The command
fails on generic UniProt groundings, inactive/error responses, secondary rather
than primary accessions, taxon/status mismatches, or stale declared versions.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys
import time
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Iterable

import yaml

from traitmech.validation.protein_example import (
    primary_reference,
    structure_declaration_errors,
    structure_references,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
REPO = REPO_ROOT
TRAITS = REPO_ROOT / "data" / "traits"
REPORT = REPO_ROOT / "reports" / "uniprot_grounding_audit.tsv"
API = "https://rest.uniprot.org/uniprotkb/{acc}.json"

INVENTORY_FIELDS = (
    "file",
    "graph_id",
    "node_id",
    "label",
    "usage",
    "accession",
    "declared_taxon_id",
    "declared_taxon_label",
    "declared_entry_status",
    "declared_entry_version",
    "declared_sequence_version",
)

FIELDS = [
    "file",
    "graph_id",
    "node_id",
    "label",
    "usage",
    "accession",
    "declared_taxon_id",
    "declared_taxon_label",
    "declared_entry_status",
    "declared_entry_version",
    "declared_sequence_version",
    "status",
    "primary_accession",
    "primary_accession_match",
    "uniprot_name",
    "gene_symbol",
    "organism",
    "uniprot_taxon_id",
    "taxon_match",
    "entry_status_match",
    "entry_version",
    "entry_version_match",
    "sequence_version",
    "sequence_version_match",
    "proteome_ids",
    "replacement",
    "reused_in_n_files",
    "finding",
]

# Legacy clean rows may be migrated by --merge-existing. They cannot establish
# a new structure declaration: the inventory and native proof checks reject it.
LEGACY_FIELDS = FIELDS.copy()
INVENTORY_FIELDS += ("declared_experimental_structure", "declared_structure_references")
FIELDS[-1:-1] = [
    "declared_experimental_structure",
    "declared_structure_references",
    "protein_existence",
    "experimental_structures",
]
EXPERIMENTAL_PDB_METHODS = frozenset({"X-ray", "NMR", "EM", "Neutron"})


def experimental_structure_links(data: dict[str, Any]) -> dict[str, list[str]]:
    """Match experimental PDB cross-references to their native citation evidence."""
    structures = {
        str(xref.get("id"))
        for xref in data.get("uniProtKBCrossReferences") or []
        if xref.get("database") == "PDB"
        and any(
            prop.get("key") == "Method" and prop.get("value") in EXPERIMENTAL_PDB_METHODS
            for prop in xref.get("properties") or []
        )
    }
    linked: dict[str, set[str]] = {}
    for reference in data.get("references") or []:
        citations = {
            ref
            for xref in (reference.get("citation") or {}).get("citationCrossReferences") or []
            if (ref := primary_reference(
                ("PMID" if xref.get("database") == "PubMed" else str(xref.get("database")))
                + ":" + str(xref.get("id") or "")
            ))
        }
        for evidence in reference.get("evidences") or []:
            if evidence.get("source") == "PDB" and evidence.get("id") in structures:
                linked.setdefault("PDB:" + evidence["id"], set()).update(citations)
    return {key: sorted(value) for key, value in sorted(linked.items())}


def _structure_findings(example: dict[str, Any], resolved: dict[str, Any]) -> list[str]:
    """Verify a declared route from live fields or the same saved native fields."""
    structure = str(example.get("experimental_structure") or "")
    if not structure:
        return []
    findings = structure_declaration_errors(example)
    if not str(resolved.get("protein_existence") or "").startswith("1:"):
        findings.append("EXPERIMENTAL_STRUCTURE_NO_PROTEIN_LEVEL_EVIDENCE")
    links = resolved.get("experimental_structures") or {}
    if isinstance(links, str):
        try:
            links = json.loads(links)
        except json.JSONDecodeError:
            links = {}
    refs = links.get(structure) if isinstance(links, dict) else None
    if not isinstance(refs, list) or not refs or not all(isinstance(ref, str) for ref in refs):
        findings.append("EXPERIMENTAL_STRUCTURE_NOT_VERIFIED")
    elif not set(structure_references(example)).intersection(refs):
        findings.append("EXPERIMENTAL_STRUCTURE_CITATION_MISMATCH")
    return findings


def _declared_structure_fields(example: dict[str, Any]) -> dict[str, str]:
    structure = str(example.get("experimental_structure") or "")
    return {
        "declared_experimental_structure": structure,
        "declared_structure_references": json.dumps(structure_references(example), separators=(",", ":")) if structure else "",
    }


def iter_nodes(traits_dir: Path = TRAITS):
    """Yield ``(path, graph_id, node)`` for every causal node."""
    for path in sorted(traits_dir.glob("*/*.yaml")):
        try:
            record = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError as exc:
            print(f"WARN: unparseable {path}: {exc}", file=sys.stderr)
            continue
        for graph in record.get("causal_graphs") or []:
            for node in graph.get("nodes") or []:
                if isinstance(node, dict):
                    yield path, graph.get("graph_id", ""), node


def iter_gene_nodes(traits_dir: Path = TRAITS):
    """Yield gene/protein nodes for callers that need the legacy subset."""
    yield from (
        item for item in iter_nodes(traits_dir) if item[2].get("node_type") == "GENE_OR_PROTEIN"
    )


def iter_uses(
    nodes: Iterable[tuple[Path, str, dict[str, Any]]],
) -> list[dict[str, Any]]:
    """Flatten prohibited generic groundings and valid exemplar locations."""
    uses: list[dict[str, Any]] = []
    for path, graph_id, node in nodes:
        grounding = str(node.get("grounding") or "")
        if grounding.startswith("UniProtKB:"):
            uses.append(
                {
                    "path": path,
                    "graph_id": graph_id,
                    "node": node,
                    "usage": "GENERIC_GROUNDING",
                    "accession": grounding.split(":", 1)[1],
                    "example": {},
                }
            )
        for example in node.get("protein_examples") or []:
            if not isinstance(example, dict):
                continue
            uniprot_id = str(example.get("uniprot_id") or "")
            if not uniprot_id.startswith("UniProtKB:"):
                continue
            uses.append(
                {
                    "path": path,
                    "graph_id": graph_id,
                    "node": node,
                    "usage": "PROTEIN_EXAMPLE",
                    "accession": uniprot_id.split(":", 1)[1],
                    "example": example,
                }
            )
    return uses


def _protein_name(data: dict[str, Any]) -> str:
    description = data.get("proteinDescription") or {}
    named = description.get("recommendedName") or next(
        iter(description.get("submissionNames") or []), {}
    )
    return str((named.get("fullName") or {}).get("value") or "")


def _gene_symbol(data: dict[str, Any]) -> str:
    first = next(iter(data.get("genes") or []), {})
    return str((first.get("geneName") or {}).get("value") or "")


RETRYABLE_HTTP_CODES = frozenset({429, 500, 502, 503, 504})


def fetch(
    accession: str,
    delay: float = 0.1,
    *,
    max_retries: int = 3,
    retry_delay: float | None = None,
) -> dict[str, Any]:
    """Resolve one accession and normalize the fields the audit compares."""
    base_backoff = (
        (0.0 if delay == 0 else max(delay, 0.5))
        if retry_delay is None
        else retry_delay
    )
    url = API.format(acc=accession)
    data: dict[str, Any] | None = None
    for attempt in range(max_retries + 1):
        if attempt == 0:
            time.sleep(delay)
        else:
            time.sleep(base_backoff * (2 ** (attempt - 1)))
        try:
            with urllib.request.urlopen(url, timeout=30) as resp:
                data = json.load(resp)
            break
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return {"status": "deleted"}
            if exc.code in RETRYABLE_HTTP_CODES and attempt < max_retries:
                continue
            return {"status": "error", "uniprot_name": f"HTTP {exc.code}"}
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            if (
                isinstance(exc, (urllib.error.URLError, TimeoutError))
                and attempt < max_retries
            ):
                continue
            return {"status": "error", "uniprot_name": str(exc)[:120]}
    assert data is not None

    entry_type = str(data.get("entryType") or "")
    if entry_type == "Inactive":
        reason = data.get("inactiveReason") or {}
        kind = str(reason.get("inactiveReasonType") or "deleted").lower()
        return {
            "status": kind,
            "replacement": ",".join(reason.get("mergeDemergeTo") or []),
        }

    reviewed = "reviewed" in entry_type.lower() and "unreviewed" not in entry_type.lower()
    audit = data.get("entryAudit") or {}
    organism = data.get("organism") or {}
    proteomes = sorted(
        {
            str(xref.get("id"))
            for xref in data.get("uniProtKBCrossReferences") or []
            if xref.get("database") == "Proteomes" and xref.get("id")
        }
    )
    return {
        "status": "reviewed" if reviewed else "unreviewed",
        "entry_status": "REVIEWED" if reviewed else "UNREVIEWED",
        "primary_accession": str(data.get("primaryAccession") or ""),
        "uniprot_name": _protein_name(data),
        "gene_symbol": _gene_symbol(data),
        "organism": str(organism.get("scientificName") or ""),
        "taxon_id": str(organism.get("taxonId") or ""),
        "entry_version": audit.get("entryVersion", ""),
        "sequence_version": audit.get("sequenceVersion", ""),
        "proteome_ids": ",".join(proteomes),
        "protein_existence": str(data.get("proteinExistence") or ""),
        "experimental_structures": experimental_structure_links(data),
    }


def _same(declared: Any, resolved: Any) -> str:
    """Return YES/NO, or SKIPPED when no declaration was made."""
    if declared in (None, ""):
        return "SKIPPED"
    return "YES" if str(declared) == str(resolved) else "NO"


def _contains(declared: Any, resolved_csv: Any) -> str:
    """Compare an optional declaration with a comma-separated resolved set."""
    if declared in (None, ""):
        return "SKIPPED"
    resolved = {item for item in str(resolved_csv or "").split(",") if item}
    return "YES" if str(declared) in resolved else "NO"


def result_row(use: dict[str, Any], resolved: dict[str, Any], reuse: int) -> dict[str, Any]:
    """Combine one declared use with a normalized UniProt response."""
    example = use["example"]
    accession = use["accession"]
    declared_taxon = str(example.get("taxon_id") or "").removeprefix("NCBITaxon:")
    primary_match = _same(accession, resolved.get("primary_accession"))
    taxon_match = _same(declared_taxon, resolved.get("taxon_id"))
    status_match = _same(example.get("entry_status"), resolved.get("entry_status"))
    entry_version_match = _same(example.get("entry_version"), resolved.get("entry_version"))
    sequence_version_match = _same(
        example.get("sequence_version"), resolved.get("sequence_version")
    )
    proteome_match = _contains(example.get("proteome_id"), resolved.get("proteome_ids"))

    findings: list[str] = []
    status = resolved.get("status", "error")
    if use["usage"] == "GENERIC_GROUNDING":
        findings.append("GENERIC_UNIPROT_GROUNDING")
    if status not in {"reviewed", "unreviewed"}:
        findings.append(f"UNIPROT_{str(status).upper()}")
    if primary_match == "NO":
        findings.append("NOT_PRIMARY_ACCESSION")
    if taxon_match == "NO":
        findings.append("TAXON_MISMATCH")
    if status_match == "NO":
        findings.append("ENTRY_STATUS_MISMATCH")
    if entry_version_match == "NO":
        findings.append("ENTRY_VERSION_MISMATCH")
    if sequence_version_match == "NO":
        findings.append("SEQUENCE_VERSION_MISMATCH")
    if proteome_match == "NO":
        findings.append("PROTEOME_MISMATCH")
    findings.extend(_structure_findings(example, resolved))

    path: Path = use["path"]
    try:
        file_label = path.relative_to(REPO).as_posix()
    except ValueError:
        file_label = path.as_posix()
    node = use["node"]
    return {
        "file": file_label,
        "graph_id": use["graph_id"],
        "node_id": node.get("node_id", ""),
        "label": node.get("label", ""),
        "usage": use["usage"],
        "accession": accession,
        "declared_taxon_id": example.get("taxon_id", ""),
        "declared_taxon_label": example.get("taxon_label", ""),
        "declared_entry_status": example.get("entry_status", ""),
        "declared_entry_version": example.get("entry_version", ""),
        "declared_sequence_version": example.get("sequence_version", ""),
        **_declared_structure_fields(example),
        "status": status,
        "primary_accession": resolved.get("primary_accession", ""),
        "primary_accession_match": primary_match,
        "uniprot_name": resolved.get("uniprot_name", ""),
        "gene_symbol": resolved.get("gene_symbol", ""),
        "organism": resolved.get("organism", ""),
        "uniprot_taxon_id": (
            f"NCBITaxon:{resolved['taxon_id']}" if resolved.get("taxon_id") else ""
        ),
        "taxon_match": taxon_match,
        "entry_status_match": status_match,
        "entry_version": resolved.get("entry_version", ""),
        "entry_version_match": entry_version_match,
        "sequence_version": resolved.get("sequence_version", ""),
        "sequence_version_match": sequence_version_match,
        "proteome_ids": resolved.get("proteome_ids", ""),
        "protein_existence": resolved.get("protein_existence", "") if example.get("experimental_structure") else "",
        "experimental_structures": json.dumps(resolved.get("experimental_structures") or {}, sort_keys=True, separators=(",", ":")) if example.get("experimental_structure") else "",
        "replacement": resolved.get("replacement", ""),
        "reused_in_n_files": reuse,
        "finding": "|".join(findings),
    }


def _normalize_accessions(accessions: Iterable[str] | None) -> set[str]:
    """Normalize repeatable/comma-separated accession filters (with or without UniProtKB:)."""
    if not accessions:
        return set()
    normalized: set[str] = set()
    for raw in accessions:
        for token in str(raw).split(","):
            cleaned = token.strip().removeprefix("UniProtKB:").strip()
            if cleaned:
                normalized.add(cleaned)
    return normalized


def _is_reusable_existing_row(use: dict[str, Any], row: dict[str, str]) -> bool:
    """Return True if an existing report row is clean and matches ``use`` offline."""
    expected_declared = declared_inventory_row(use)
    actual_declared = {k: str(row.get(k, "") or "") for k in INVENTORY_FIELDS}
    if expected_declared != actual_declared:
        return False
    if str(row.get("finding", "") or ""):
        return False
    acc = expected_declared["accession"]
    if str(row.get("primary_accession_match", "") or "") != "YES" or acc != str(
        row.get("primary_accession", "") or ""
    ):
        return False
    if str(row.get("taxon_match", "") or "") != "YES" or str(
        row.get("declared_taxon_id", "") or ""
    ) != str(row.get("uniprot_taxon_id", "") or ""):
        return False
    if str(row.get("entry_status_match", "") or "") != "YES" or str(
        row.get("declared_entry_status", "") or ""
    ) != str(row.get("status", "") or "").upper():
        return False
    if str(row.get("entry_version_match", "") or "") != "YES" or str(
        row.get("declared_entry_version", "") or ""
    ) != str(row.get("entry_version", "") or ""):
        return False
    seq_match = str(row.get("sequence_version_match", "") or "")
    if seq_match not in ("YES", "N/A") or (
        seq_match == "YES"
        and str(row.get("declared_sequence_version", "") or "")
        != str(row.get("sequence_version", "") or "")
    ):
        return False
    if _contains(use["example"].get("proteome_id"), row.get("proteome_ids", "")) == "NO":
        return False
    if _structure_findings(use["example"], row):
        return False
    return True


def load_report_rows(report_path: Path = REPORT) -> list[dict[str, str]]:
    """Read existing TSV rows from ``report_path`` and verify its header."""
    if not report_path.exists():
        return []
    with report_path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if list(reader.fieldnames or []) not in (FIELDS, LEGACY_FIELDS):
            raise ValueError(f"header mismatch in {report_path}: got {reader.fieldnames}")
        return [
            {field: str(row.get(field, "") or "") for field in FIELDS}
            for row in reader
        ]


def audit_uses(
    uses: list[dict[str, Any]],
    *,
    delay: float = 0.1,
    resolver=None,
    existing_rows: Iterable[dict[str, Any]] | None = None,
    accessions: Iterable[str] | None = None,
) -> list[dict[str, Any]]:
    """Resolve unique accessions and return one comparison row per use.

    When ``existing_rows`` is provided (incremental merge mode), unchanged clean
    rows whose declared metadata matches the corpus and whose accession is not in
    ``accessions`` are preserved without calling ``resolver``, while newly added,
    modified, dirty, or explicitly requested ``accessions`` are live-audited and
    emitted in ``uses`` corpus order. When ``existing_rows`` is ``None`` and
    ``accessions`` is provided, only uses matching ``accessions`` are audited.
    """
    if resolver is None:
        resolver = fetch
    forced_accessions = _normalize_accessions(accessions)
    if existing_rows is None and forced_accessions:
        uses = [use for use in uses if use["accession"] in forced_accessions]

    files_per_accession: dict[str, set[str]] = defaultdict(set)
    for use in uses:
        files_per_accession[use["accession"]].add(use["path"].as_posix())

    reused_by_index: dict[int, dict[str, Any]] = {}
    if existing_rows is not None:
        pool: dict[tuple[str, str, str, str, str], list[dict[str, str]]] = defaultdict(list)
        for raw_row in existing_rows:
            norm_row = {field: str(raw_row.get(field, "") or "") for field in FIELDS}
            key = _inventory_key({k: norm_row[k] for k in INVENTORY_FIELDS})
            pool[key].append(norm_row)

        for idx, use in enumerate(uses):
            if use["accession"] in forced_accessions:
                continue
            key = _inventory_key(declared_inventory_row(use))
            candidates = pool.get(key) or []
            for cand_idx, cand in enumerate(candidates):
                if _is_reusable_existing_row(use, cand):
                    candidates.pop(cand_idx)
                    reused_by_index[idx] = {
                        **cand,
                        "reused_in_n_files": len(files_per_accession[use["accession"]]),
                    }
                    break

    to_fetch = sorted(
        {
            use["accession"]
            for idx, use in enumerate(uses)
            if idx not in reused_by_index
        }
    )
    resolved = {accession: resolver(accession, delay) for accession in to_fetch}
    return [
        reused_by_index[idx]
        if idx in reused_by_index
        else result_row(
            use,
            resolved[use["accession"]],
            len(files_per_accession[use["accession"]]),
        )
        for idx, use in enumerate(uses)
    ]


def write_report(rows: list[dict[str, Any]], out: Path = REPORT) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    buffer = io.StringIO()
    writer = csv.DictWriter(
        buffer, fieldnames=FIELDS, delimiter="\t", lineterminator="\n"
    )
    writer.writeheader()
    writer.writerows(rows)
    out.write_text(buffer.getvalue().replace('\t\n', '\t""\n'), encoding="utf-8")


def declared_inventory_row(use: dict[str, Any]) -> dict[str, str]:
    """Extract the offline-verifiable declared columns for one UniProtKB use."""
    example = use["example"]
    path: Path = use["path"]
    try:
        file_label = path.relative_to(REPO).as_posix()
    except ValueError:
        file_label = path.as_posix()
    node = use["node"]
    entry_version = example.get("entry_version")
    sequence_version = example.get("sequence_version")
    return {
        "file": file_label,
        "graph_id": str(use["graph_id"]),
        "node_id": str(node.get("node_id", "")),
        "label": str(node.get("label", "")),
        "usage": str(use["usage"]),
        "accession": str(use["accession"]),
        "declared_taxon_id": str(example.get("taxon_id", "") or ""),
        "declared_taxon_label": str(example.get("taxon_label", "") or ""),
        "declared_entry_status": str(example.get("entry_status", "") or ""),
        "declared_entry_version": "" if entry_version is None else str(entry_version),
        "declared_sequence_version": "" if sequence_version is None else str(sequence_version),
        **_declared_structure_fields(example),
    }


def _inventory_key(row: dict[str, str]) -> tuple[str, str, str, str, str]:
    return (
        row["file"],
        row["graph_id"],
        row["node_id"],
        row["usage"],
        row["accession"],
    )


def check_inventory(traits_dir: Path = TRAITS, report_path: Path = REPORT) -> list[str]:
    """Verify offline that ``report_path`` matches all declared corpus UniProtKB uses."""
    if not report_path.exists():
        return [f"missing report: {report_path}"]

    uses = iter_uses(iter_nodes(traits_dir))
    expected_rows = [declared_inventory_row(use) for use in uses]
    files_per_accession: dict[str, set[str]] = defaultdict(set)
    for row in expected_rows:
        files_per_accession[row["accession"]].add(row["file"])

    with report_path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if list(reader.fieldnames or []) != FIELDS:
            return [f"header mismatch in {report_path}: got {reader.fieldnames}"]
        report_rows = list(reader)

    errors: list[str] = []
    expected_by_key = Counter(_inventory_key(r) for r in expected_rows)
    actual_by_key = Counter(
        _inventory_key({k: str(r.get(k, "") or "") for k in INVENTORY_FIELDS})
        for r in report_rows
    )
    for key, count in sorted((expected_by_key - actual_by_key).items()):
        errors.append(
            f"missing from report ({count}x): {key[0]}#{key[1]}:{key[2]} ({key[3]} {key[4]})"
        )
    for key, count in sorted((actual_by_key - expected_by_key).items()):
        errors.append(
            f"stale in report ({count}x): {key[0]}#{key[1]}:{key[2]} ({key[3]} {key[4]})"
        )

    actual_declared = [
        {k: str(r.get(k, "") or "") for k in INVENTORY_FIELDS} for r in report_rows
    ]
    if not errors and actual_declared != expected_rows:
        for idx, (exp, act) in enumerate(zip(expected_rows, actual_declared), start=1):
            if exp != act:
                diffs = [
                    f"{k}: corpus={exp[k]!r} vs report={act[k]!r}"
                    for k in INVENTORY_FIELDS
                    if exp[k] != act[k]
                ]
                errors.append(
                    f"row {idx} ({exp['file']}#{exp['graph_id']}:{exp['node_id']} {exp['accession']}) "
                    f"declared metadata mismatch: {', '.join(diffs)}"
                )

    for idx, r in enumerate(report_rows, start=1):
        finding = str(r.get("finding", "") or "")
        if finding:
            errors.append(
                f"row {idx} ({r.get('file', '')}#{r.get('graph_id', '')}:{r.get('node_id', '')} "
                f"{r.get('accession', '')}) has unresolved finding: {finding}"
            )
        acc = str(r.get("accession", "") or "")
        if acc in files_per_accession:
            expected_reuse = str(len(files_per_accession[acc]))
            actual_reuse = str(r.get("reused_in_n_files", "") or "")
            if actual_reuse != expected_reuse:
                errors.append(
                    f"row {idx} ({r.get('file', '')} {acc}) reused_in_n_files={actual_reuse!r}, "
                    f"expected {expected_reuse!r}"
                )
        row_label = f"row {idx} ({r.get('file', '')}#{r.get('graph_id', '')}:{r.get('node_id', '')} {acc})"
        # The inventory comparison above binds order and multiplicity, including
        # repeated accession uses. Do not collapse their declarations by key.
        example = uses[idx - 1]["example"] if idx <= len(uses) else {}
        for finding in _structure_findings(example, r):
            errors.append(f"{row_label} has invalid experimental structure proof: {finding}")
        if str(r.get("primary_accession_match", "") or "") != "YES" or acc != str(
            r.get("primary_accession", "") or ""
        ):
            errors.append(
                f"{row_label} primary_accession_match={r.get('primary_accession_match')!r} "
                f"(accession={acc!r}, primary_accession={r.get('primary_accession')!r})"
            )
        if str(r.get("taxon_match", "") or "") != "YES" or str(
            r.get("declared_taxon_id", "") or ""
        ) != str(r.get("uniprot_taxon_id", "") or ""):
            errors.append(
                f"{row_label} taxon_match={r.get('taxon_match')!r} "
                f"(declared_taxon_id={r.get('declared_taxon_id')!r}, uniprot_taxon_id={r.get('uniprot_taxon_id')!r})"
            )
        if str(r.get("entry_status_match", "") or "") != "YES" or str(
            r.get("declared_entry_status", "") or ""
        ) != str(r.get("status", "") or "").upper():
            errors.append(
                f"{row_label} entry_status_match={r.get('entry_status_match')!r} "
                f"(declared_entry_status={r.get('declared_entry_status')!r}, status={r.get('status')!r})"
            )
        if str(r.get("entry_version_match", "") or "") != "YES" or str(
            r.get("declared_entry_version", "") or ""
        ) != str(r.get("entry_version", "") or ""):
            errors.append(
                f"{row_label} entry_version_match={r.get('entry_version_match')!r} "
                f"(declared_entry_version={r.get('declared_entry_version')!r}, entry_version={r.get('entry_version')!r})"
            )
        seq_match = str(r.get("sequence_version_match", "") or "")
        if seq_match not in ("YES", "N/A") or (
            seq_match == "YES"
            and str(r.get("declared_sequence_version", "") or "")
            != str(r.get("sequence_version", "") or "")
        ):
            errors.append(
                f"{row_label} sequence_version_match={seq_match!r} "
                f"(declared_sequence_version={r.get('declared_sequence_version')!r}, sequence_version={r.get('sequence_version')!r})"
            )

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--traits-dir", type=Path, default=TRAITS)
    parser.add_argument("--out", type=Path, default=REPORT)
    parser.add_argument(
        "--delay",
        type=float,
        default=0.1,
        help="seconds to sleep between UniProt requests (default 0.1)",
    )
    parser.add_argument(
        "--check-inventory",
        action="store_true",
        help=(
            "offline structural check that --out matches all in-corpus "
            "UniProtKB uses and has zero unresolved findings"
        ),
    )
    parser.add_argument(
        "--merge-existing",
        action="store_true",
        help=(
            "preserve unchanged clean rows from --out and live-audit only "
            "newly added, modified, dirty, or --accession-selected uses"
        ),
    )
    parser.add_argument(
        "--accession",
        dest="accessions",
        action="append",
        default=[],
        metavar="ACC",
        help=(
            "accession (or comma-separated accessions, with or without "
            "UniProtKB: prefix) to live-audit; implies --merge-existing when "
            "--out already exists"
        ),
    )
    args = parser.parse_args(argv)

    if args.check_inventory:
        errors = check_inventory(args.traits_dir, args.out)
        if errors:
            for err in errors:
                print(f"ERROR: {err}", file=sys.stderr)
            return 1
        uses = iter_uses(iter_nodes(args.traits_dir))
        print(f"uniprot grounding inventory OK: {len(uses)} uses match {args.out}")
        return 0

    nodes = list(iter_nodes(args.traits_dir))
    uses = iter_uses(nodes)
    existing_rows: list[dict[str, str]] | None = None
    if args.merge_existing or (args.accessions and args.out.exists()):
        existing_rows = load_report_rows(args.out)
    rows = audit_uses(
        uses,
        delay=args.delay,
        existing_rows=existing_rows,
        accessions=args.accessions or None,
    )
    write_report(rows, args.out)

    gene_nodes = [item for item in nodes if item[2].get("node_type") == "GENE_OR_PROTEIN"]
    by_prefix: Counter[str] = Counter()
    for _, _, node in gene_nodes:
        grounding = str(node.get("grounding") or "")
        by_prefix[grounding.split(":", 1)[0] if grounding else "(ungrounded)"] += 1
    print(f"GENE_OR_PROTEIN nodes: {len(gene_nodes)}")
    print(f"  ungrounded (label only): {by_prefix['(ungrounded)']}")
    for prefix in sorted(p for p in by_prefix if p != "(ungrounded)"):
        print(f"  {prefix + '-grounded:':24s} {by_prefix[prefix]}")
    print(f"  UniProtKB uses: {len(rows)}")
    print(f"  unique accessions: {len({row['accession'] for row in rows})}")
    print(f"  findings: {sum(bool(row['finding']) for row in rows)}")
    print(f"wrote {args.out}")
    return int(any(row["finding"] for row in rows))


if __name__ == "__main__":
    raise SystemExit(main())
