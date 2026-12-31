"""Duplicate-looking graphs can describe different intervals of one measurement."""

import pytest

from scripts.trait_priority import build_queue


def _queue(*definitions):
    # All siblings have identical graph labels. Use a synthetic measurement so
    # the decision cannot depend on a particular ontology ID or family name.
    corpus = []
    for index, definition in enumerate(definitions):
        doc = {
            "identifier": f"example:{index}",
            "label": f"activity range mid{index}",
            "definition": definition,
            "term_kind": "CLASS",
            "parent_traits": ["example:activity_range"],
            "canonical_examples": [{"note": f"An observation from {index} to {index + 1}."}],
            "causal_graphs": [
                {
                    "nodes": [
                        {"node_id": "a", "label": "rate"},
                        {"node_id": "b", "label": "growth"},
                    ],
                    "edges": [{"subject": "a", "predicate": "defines", "object": "b"}],
                }
            ],
        }
        corpus.append((f"data/traits/environment/measure_{index}.yaml", doc))
    rows, meta = build_queue(corpus)
    assert meta["mean_sibling_overlap"] == 1.0  # raw graph overlap remains visible
    return [r["action"] for r in rows]


@pytest.mark.parametrize(
    "definitions",
    [
        ("At most approximately 1%", "Between approximately 1 and 3%", "Above approximately 3%"),
        ("Within approximately pH 0 to 4", "Within pH 4 to 6", "Within pH 6 to 7"),
        ("From 0.5% through 2%", "From 2% through 2.5%", "2.5% or more"),
        ("At or below −5 °C", "Between −5 and 0 °C", "0–5 °C"),
        ("Less than 5", "At most 5", "More than 5"),
    ],
)
def test_distinct_numeric_bounds_prevent_merging_identical_graphs(definitions):
    assert _queue(*definitions) == ["DEEPEN_CAUSAL_GRAPH"] * 3


def test_same_bounds_still_lump_even_with_a_distinct_sibling():
    assert _queue("Between 1 and 3%", "1.0 to 3.00%", "Between 3 and 8%") == [
        "LUMP_INTO_PARENT",
        "LUMP_INTO_PARENT",
        "DEEPEN_CAUSAL_GRAPH",
    ]


def test_unbounded_siblings_still_lump_even_with_a_distinct_sibling():
    assert _queue("Activity in strain 23.", "Activity in strain 81.", "Above 5%") == [
        "LUMP_INTO_PARENT",
        "LUMP_INTO_PARENT",
        "DEEPEN_CAUSAL_GRAPH",
    ]


def test_example_numbers_do_not_define_class_bounds():
    assert _queue("Activity.", "Activity.", "Activity.") == ["LUMP_INTO_PARENT"] * 3
