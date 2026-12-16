"""Unit tests for the page stamp in scripts/render_trait_pages.py.

The stamp is what makes `pages/` verifiable by regenerate-and-diff (#228). Its
whole job is normalisation — mixed offsets, the 'Z' suffix, both YAML shapes —
so these assert that every shape a curation_history entry can legitimately take
is actually counted, and that nothing reintroduces wall-clock nondeterminism.
"""

from __future__ import annotations

import gzip
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from render_trait_pages import (  # noqa: E402
    corpus_timestamp,
    load_traits,
    reciprocal_neighbor_edges,
    template_environment,
    write_html,
)


@pytest.mark.parametrize("category", ["trait_category: null\n", ""])
def test_missing_categories_use_the_native_other_route(tmp_path, monkeypatch, category):
    monkeypatch.setattr("render_trait_pages.TRAITS_DIR", tmp_path)
    (tmp_path / "example.yaml").write_text("identifier: TEST:1\n" + category)
    [(_, record)] = load_traits()
    assert record["trait_category"] == "OTHER"


@pytest.mark.parametrize(("source", "expected"), [
    ("released", "contains kg-microbe DeepWalk v3 vectors (512-D, 2026-06-26)"),
    ("missing", "The saved file deepwalk_traits.tsv.gz is unavailable."),
    ("changed", "The source release of deepwalk_traits.tsv.gz is unverified."),
    ("standalone", "The source release of deepwalk_traits.tsv.gz is unverified."),
])
def test_vector_release_is_specific_to_file_sections(tmp_path, monkeypatch, source, expected):
    if source in {"changed", "missing"}:
        monkeypatch.setattr("render_trait_pages.EMBED_DIR", tmp_path)
        if source == "changed":
            (tmp_path / "deepwalk_traits.tsv.gz").write_bytes(gzip.compress(b"id\tdim1\n"))
    env = template_environment()
    if source == "standalone":
        env.globals.pop("matched_vector_source")

    for name in ("graph.html", "umap.html"):
        html = env.get_template(name).render(n_points=1, n_edges=0)
        body, footer = html.split("<footer", 1)
        assert expected in footer and "deepwalk_traits.tsv.gz" in footer
        assert "deepwalk_traits.tsv.gz" not in body and "2026-06-26" not in body
        assert "2026-04-25" not in html
        if source != "released":
            assert "2026-06-26" not in html
        if name == "umap.html":
            assert "PaCMAP projection" in body and "n_neighbors=15" not in body

    for nodes in ([], ["node:1"]):
        html = env.get_template("trait.html").render(
            trait={"identifier": "example:1", "label": "Example"},
            kgm_match={"n_kgm_nodes": len(nodes), "kgm_nodes": nodes},
            nearest_neighbors=[{"label": "Other", "page": "other.html", "similarity": 0.8}],
        )
        body, footer = html.split("<footer", 1)
        assert expected in footer and "deepwalk_traits.tsv.gz" in footer
        context = body.split('<div class="card kg-context">', 1)[1].split("</div>", 1)[0]
        neighbors = body.split("<h2>Nearest neighbors in embedding space</h2>", 1)[1].split("</div>", 1)[0]
        if nodes:
            assert expected in context and "deepwalk_traits.tsv.gz" in context
        else:
            assert "No kg-microbe node embedding matched this record" in context
            assert "deepwalk_traits.tsv.gz" not in context
        assert "deepwalk_traits.tsv.gz" not in neighbors and "2026-06-26" not in neighbors
        if source != "released":
            assert "2026-06-26" not in html


def _doc(*timestamps):
    return [(None, {"curation_history": [{"timestamp": t} for t in timestamps]})]


def test_picks_the_latest_timestamp():
    assert corpus_timestamp(_doc(
        "2026-05-05T01:35:46+00:00",
        "2026-08-03T22:40:00Z",
        "2026-06-24T17:21:13Z",
    )) == "2026-08-03 22:40 UTC"


def test_z_suffix_and_explicit_offset_compare_correctly():
    """'2026-01-01T00:00:00Z' is EARLIER than '2026-01-01T01:00:00+00:00'.

    Comparing the raw strings would get this right by luck; comparing a naive
    parse of a '-07:00' value would not, which is why everything is normalised
    to UTC first.
    """
    assert corpus_timestamp(_doc(
        "2026-01-01T00:00:00Z",
        "2026-01-01T01:00:00+00:00",
    )) == "2026-01-01 01:00 UTC"


def test_offsets_are_normalised_not_string_compared():
    """18:00-07:00 is 01:00Z the NEXT day, so it must win over 12:00Z."""
    assert corpus_timestamp(_doc(
        "2026-03-01T12:00:00Z",
        "2026-03-01T18:00:00-07:00",
    )) == "2026-03-02 01:00 UTC"


def test_datetime_typed_timestamps_are_counted():
    """PyYAML resolves an UNQUOTED ISO timestamp to a datetime, not a str.

    Accepting only str silently dropped those, so a single unquoted entry would
    make the stamp go stale or backwards with no signal — the silent-zero
    failure this whole gate family exists to prevent.
    """
    aware = datetime(2026, 9, 1, 12, 0, tzinfo=timezone.utc)
    assert corpus_timestamp(_doc(aware)) == "2026-09-01 12:00 UTC"
    assert corpus_timestamp(_doc("2026-01-01T00:00:00Z", aware)) == "2026-09-01 12:00 UTC"


def test_naive_datetimes_are_assumed_utc_not_discarded():
    assert corpus_timestamp(_doc(datetime(2026, 9, 1, 12, 0))) == "2026-09-01 12:00 UTC"


def test_unparsable_and_missing_entries_are_skipped_not_fatal():
    assert corpus_timestamp(_doc("not a date", None, 42, "2026-04-01T00:00:00Z")) \
        == "2026-04-01 00:00 UTC"


def test_no_usable_timestamp_returns_empty_never_the_clock():
    """Falling back to now() would restore the nondeterminism #228 removed."""
    assert corpus_timestamp(_doc("not a date")) == ""
    assert corpus_timestamp([(None, {})]) == ""
    assert corpus_timestamp([]) == ""


def test_is_a_pure_function_of_the_data():
    """Same input twice — the property that makes regenerate-and-diff work."""
    docs = _doc("2026-05-05T01:35:46+00:00")
    assert corpus_timestamp(docs) == corpus_timestamp(docs)


def test_real_corpus_yields_a_stamp():
    """Guards the live tree: if every timestamp stopped parsing, the footer
    would silently omit its curation date and nobody would notice."""
    import yaml
    traits = []
    for p in sorted((REPO_ROOT / "data" / "traits").rglob("*.yaml")):
        doc = yaml.safe_load(p.read_text())
        if isinstance(doc, dict):
            traits.append((p, doc))
    assert corpus_timestamp(traits), "no parsable curation_history timestamp in the corpus"


def test_write_html_strips_trailing_whitespace(tmp_path):
    out = tmp_path / "page.html"

    write_html(out, "<pre>E. coli \n</pre>\n<p>kept</p>  \n   ")

    assert out.read_text() == "<pre>E. coli\n</pre>\n<p>kept</p>\n"


def test_reciprocal_neighbor_edges_are_unique_stable_and_in_scope():
    neighbors = {
        "A": [{"id": "B"}, {"id": "C"}, {"id": "outside"}],
        "B": [{"id": "A"}],
        "C": [{"id": "A"}, {"id": "C"}],
        "outside": [{"id": "A"}],
    }
    assert reciprocal_neighbor_edges(neighbors, {"A", "B", "C"}) == [
        {"source": "A", "target": "B"},
        {"source": "A", "target": "C"},
    ]


def test_graph_and_umap_use_one_category_filter_and_graph_draws_links():
    graph = (REPO_ROOT / "src/traitmech/templates/graph.html").read_text()
    umap = (REPO_ROOT / "src/traitmech/templates/umap.html").read_text()
    assert 'id="category-filter"' not in graph
    assert 'id="category-filter"' not in umap
    assert 'line.graph-edge' in graph
    assert "GRAPH_EDGES" in graph


def test_text_map_counts_distinct_current_records_in_full_and_partial_projections():
    from render_trait_pages import template_environment, text_map_coverage

    env = template_environment()
    landing = env.get_template("index.html").render(total_traits=2, category_counts={})
    assert '<a class="btn" href="map.html">Text map &rarr;</a>' in landing
    template = env.get_template("map.html")
    catalogue = {"trait:a", "trait:b"}
    for ids, expected in [
        (["trait:a", "trait:b"], "2 of 2"),
        (["trait:a", "trait:a", "trait:retired"], "1 of 2"),
        ([], "0 of 2"),
    ]:
        coverage = text_map_coverage([{"id": ident} for ident in ids], catalogue)
        page = template.render(title="Text embedding map", text_coverage=coverage)
        assert f"<strong>{expected}</strong> current TraitMech records" in page
        assert "Full-corpus" not in page


def test_every_landing_stat_is_a_link_to_a_matching_view():
    landing = (REPO_ROOT / "src/traitmech/templates/index.html").read_text()

    assert '<div class="stat">' not in landing
    assert landing.count('<a class="stat" href="browse.html">') == 2
    assert '<a class="stat" href="umap.html">' in landing
    assert "a.stat:focus-visible" in landing
