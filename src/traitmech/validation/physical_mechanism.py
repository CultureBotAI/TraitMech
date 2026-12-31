"""Evidence and graph invariants for the reviewed physical-mechanism scope.

Scientific review must verify the primary observations and the physical
interpretation. The checks here enforce the traceable parts of that decision.
"""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Iterator
from typing import Any

from traitmech.validation.protein_example import primary_reference

PHYSICAL_SCOPE = "PHYSICAL_MECHANISM"
DRIVER_TYPES = {"QUALITY", "STATE", "BIOLOGICAL_PROCESS"}
PHYSICAL_TYPES = DRIVER_TYPES | {
    "TRAIT", "ORGANELLE", "CELLULAR_LOCALIZATION", "ENVIRONMENTAL_FACTOR", "CHEMICAL",
}


def _filled(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _ancestors(outcome: str, upstream: dict[str, set[str]]) -> set[str]:
    reached = {outcome}
    todo = [outcome]
    while todo:
        for key in upstream.get(todo.pop(), set()) - reached:
            reached.add(key)
            todo.append(key)
    return reached


def physical_graph_errors(record: dict[str, Any], graph: dict[str, Any]) -> Iterator[str]:
    """Check one graph in isolation, including its evidence link to an exemplar."""
    if graph.get("scope_status") != PHYSICAL_SCOPE:
        if "physical_driver" in graph:
            yield "physical_driver requires PHYSICAL_MECHANISM scope"
        return

    if not _filled(graph.get("scope_notes")):
        yield "scope_notes must explain the physical mechanism and its limits"

    nodes = graph.get("nodes")
    if not isinstance(nodes, list) or not nodes:
        yield "missing nodes"
        return
    by_id = {}
    for node in nodes:
        if not isinstance(node, dict) or not _filled(node.get("node_id")):
            yield "missing node identifier"
            return
        key = node["node_id"]
        if key in by_id:
            yield f"duplicate node {key}"
        by_id[key] = node
        if (
            not _filled(node.get("node_type"))
            or node["node_type"] not in PHYSICAL_TYPES
            or str(node.get("grounding", "")).strip().partition(":")[0].casefold()
            in {"uniprotkb", "interpro", "ncbifam", "complexportal", "pfam"}
            or any(node.get(key) for key in ("gene_symbols", "operon", "protein_examples"))
        ):
            yield f"{key} is outside the physical scope"

    driver = graph.get("physical_driver")
    if not _filled(driver) or driver not in by_id:
        yield "physical_driver must name a local node"
        return
    if (
        not _filled(by_id[driver].get("node_type"))
        or by_id[driver]["node_type"] not in DRIVER_TYPES
        or not _filled(by_id[driver].get("description"))
    ):
        yield f"{driver} must describe the driving physical process, state or quality"

    anchors = [
        key for key, node in by_id.items()
        if node.get("node_type") == "TRAIT" and node.get("grounding") == record.get("identifier")
    ]
    if len(anchors) != 1 or not _filled(record.get("identifier")):
        yield "one TRAIT node must be grounded to this record"
        return

    citations = {
        primary_reference(ex.get("reference"))
        for ex in record.get("canonical_examples") or []
        if isinstance(ex, dict)
        and re.fullmatch(r"NCBITaxon:[1-9][0-9]*", str(ex.get("taxon_id", "")))
        and _filled(ex.get("taxon_label"))
    }
    edges = graph.get("edges")
    if not isinstance(edges, list) or not edges:
        yield "missing physical mechanism edges"
        return

    causal: dict[str, set[str]] = defaultdict(set)
    upstream: dict[str, set[str]] = defaultdict(set)
    for i, edge in enumerate(edges):
        if not isinstance(edge, dict):
            yield f"invalid edge {i}"
            continue
        subject, obj = edge.get("subject"), edge.get("object")
        if not all(_filled(end) and end in by_id for end in (subject, obj)) or subject == obj:
            yield f"edge {i} must connect distinct local nodes"
            continue
        if subject == anchors[0]:
            yield f"edge {i} uses the trait outcome as a cause"
        upstream[obj].add(subject)
        causes = edge.get("predicate_id") == "biolink:causes"
        if causes and edge.get("predicate") != "causes":
            yield f"edge {i} predicate must match biolink:causes"
        references = set()
        evidence = edge.get("evidence")
        if not isinstance(evidence, list) or not evidence:
            yield f"edge {i} lacks physical evidence"
            continue
        for j, item in enumerate(evidence):
            if not isinstance(item, dict) or not (
                primary_reference(item.get("reference"))
                and _filled(item.get("snippet")) and _filled(item.get("notes"))
            ):
                yield f"edge {i} evidence {j} requires a DOI or PMID, snippet and notes"
            else:
                references.add(primary_reference(item["reference"]))
        if causes and (subject != driver or references.intersection(citations)):
            causal[obj].add(subject)

    if driver not in _ancestors(anchors[0], causal):
        yield (
            "require a biolink:causes path from physical_driver to this trait "
            "whose first edge cites a canonical taxon's publication"
        )

    # The general connectivity audit walks in both directions. Here an
    # isolated measurement or an effect of the trait cannot serve as its cause.
    if missing := by_id.keys() - _ancestors(anchors[0], upstream):
        yield "no directed path to this trait from " + ", ".join(sorted(missing))
