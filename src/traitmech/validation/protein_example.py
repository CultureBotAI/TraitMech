"""Declarations required for protein examples backed by an experimental structure.

This validates provenance shape only. The native UniProt audit verifies the
structure/citation links; scientific review must still establish the protein's
role and distinguish the native sequence from the experimental construct.
"""

from __future__ import annotations

import re
from typing import Any

PDB_ID = re.compile(r"PDB:[0-9][A-Z0-9]{3}\Z")


def primary_reference(reference: Any) -> str:
    """Normalize an explicit DOI or PubMed citation, without guessing identity."""
    value = str(reference or "").strip()
    doi = re.fullmatch(r"(?:DOI:|https?://(?:dx\.)?doi\.org/)(10\.\d{4,9}/\S+)", value, re.I)
    if doi:
        return "DOI:" + doi.group(1).lower()
    pmid = re.fullmatch(r"(?:PMID:|https?://pubmed\.ncbi\.nlm\.nih\.gov/)([1-9][0-9]*)/?", value, re.I)
    return "PMID:" + pmid.group(1) if pmid else ""


def structure_references(example: dict[str, Any]) -> list[str]:
    """Primary references with complete evidence, only for a declared structure."""
    if not example.get("experimental_structure"):
        return []
    evidence = example.get("evidence")
    if not isinstance(evidence, list):
        return []
    return sorted({
        ref
        for ev in evidence
        if isinstance(ev, dict) and all(str(ev.get(k) or "").strip() for k in ("snippet", "notes"))
        if (ref := primary_reference(ev.get("reference")))
    })


def structure_declaration_errors(example: dict[str, Any]) -> list[str]:
    """Fail closed on an incomplete declared experimental-structure route."""
    if not example.get("experimental_structure"):
        return []
    errors = []
    if not PDB_ID.fullmatch(str(example["experimental_structure"])):
        errors.append("EXPERIMENTAL_STRUCTURE_INVALID_ID")
    if not structure_references(example):
        errors.append("EXPERIMENTAL_STRUCTURE_MISSING_PRIMARY_EVIDENCE")
    if any(type(example.get(k)) is not int or example[k] < 1 for k in ("entry_version", "sequence_version")):
        errors.append("EXPERIMENTAL_STRUCTURE_MISSING_VERSIONS")
    return errors
