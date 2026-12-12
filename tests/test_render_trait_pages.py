"""Unit tests for the page stamp in scripts/render_trait_pages.py.

The stamp is what makes `pages/` verifiable by regenerate-and-diff (#228). Its
whole job is normalisation — mixed offsets, the 'Z' suffix, both YAML shapes —
so these assert that every shape a curation_history entry can legitimately take
is actually counted, and that nothing reintroduces wall-clock nondeterminism.
"""

from __future__ import annotations

import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from render_trait_pages import (  # noqa: E402
    corpus_timestamp,
    matched_vector_source,
    reciprocal_neighbor_edges,
    template_environment,
    write_html,
)


def test_graph_caption_identifies_checked_in_vector_subset(tmp_path):
    template = template_environment().get_template("graph.html")
    page = tmp_path / "graph.html"
    write_html(page, template.render(n_points=1, n_edges=0, graph_edges="[]", href_by_id="{}"))
    html = page.read_text()
    assert "kg-microbe DeepWalk v3 (512-D, 2026-06-26)" in html
    assert "2026-04-25" not in html


def test_pacmap_caption_does_not_claim_umap_settings():
    html = template_environment().get_template("umap.html").render(n_points=1)
    assert "PaCMAP projection" in html
    assert "n_neighbors=15" not in html


def test_alternative_vector_bytes_do_not_inherit_release_date(tmp_path, monkeypatch):
    monkeypatch.setattr("render_trait_pages.EMBED_DIR", tmp_path)
    subset = tmp_path / "deepwalk_traits.tsv.gz"
    assert matched_vector_source(subset) == "The saved vector subset is unavailable."
    subset.write_bytes(b"a different source")
    assert matched_vector_source(subset) == "The source release of the saved vector subset is unverified."
    html = template_environment().get_template("graph.html").render(n_points=1, n_edges=0)
    assert "source release of the saved vector subset is unverified" in html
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
