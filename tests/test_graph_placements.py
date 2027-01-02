"""The two graph views explain exactly whose embedding each point uses."""

import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import render_trait_pages as pages  # noqa: E402


@pytest.fixture
def mapping(tmp_path, monkeypatch):
    monkeypatch.setattr(pages, "EMBED_DIR", tmp_path)
    (tmp_path / "metpo_to_kgm_node.tsv").write_text(
        "metpo_curie\tlabel\tcategory\tmatch_method\tn_kgm_nodes\tkgm_nodes\n"
        "M:1\tA, \"parent\" </script>\tupper\tdirect_metpo\t1\tM:1\n"
        "T:2\tChild\ttest\tparent_proxy\t1\tM:1\n"
        "T:3\tOther\ttest\tparent_proxy\t1\tM:1\n"
        "M:4\tOff map\tupper\tdirect_metpo\t1\tM:4\n"
    )
    return pages.load_match_table()


@pytest.mark.parametrize("template", ["umap.html", "graph.html"])
def test_only_plotted_traits_count_and_both_views_disclose_the_source(mapping, template):
    points = [{"id": k, "match_method": mapping[k]["match_method"]} for k in ("T:3", "M:1", "T:2")]
    placements = pages.graph_placements(points, mapping)
    html = pages.template_environment().get_template(template).render(
        placements=placements, n_points=len(points), n_edges=0, href_by_id="{}", graph_edges="[]")
    assert "<strong>1 trait</strong> uses its own graph data" in html
    assert "For the <strong>other 2</strong>" in html
    assert "nearest broader trait it can match, up to four levels higher" in html
    data = re.search(r"const PLACEMENTS = (.*);", html)[1]
    assert "</script>" not in data
    name = 'A, "parent" </script>'
    assert json.loads(data) == {
        "M:1": ["Direct", "M:1", name],
        "T:2": ["Borrowed from broader trait", "M:1", name],
        "T:3": ["Borrowed from broader trait", "M:1", name],
    }
    assert "<th>Placement</th><th>Node ID</th><th>Node name</th>" in html
    assert '["label", "id", "category", "placement", "node_id", "node_name", "x", "y"]' in html
    assert "showPlacement" in html and "textContent" in html
    assert "PLACEMENTS[d.id].map(esc)" in html and "...PLACEMENTS[d.id]" in html


@pytest.mark.parametrize("defect", ["missing", "method", "label", "self", "multiple", "other"])
def test_missing_or_inconsistent_source_is_not_published(mapping, defect):
    if defect == "missing":
        del mapping["T:2"]
    elif defect == "method":
        mapping["T:2"]["match_method"] = "direct_metpo"
    elif defect == "label":
        mapping["M:1"]["label"] = ""
    elif defect == "self":
        mapping["T:2"]["kgm_nodes"] = ["T:2"]
    elif defect == "multiple":
        mapping["T:2"]["kgm_nodes"].append("M:4")
    else:
        mapping["T:2"]["kgm_nodes"] = ["M:99"]
    with pytest.raises(ValueError, match="T:2"):
        pages.graph_placements([{"id": "T:2", "match_method": "parent_proxy"}], mapping)


@pytest.mark.parametrize("view", ["umap", "graph"])
def test_published_graph_discloses_every_plotted_node(view):
    html = (ROOT / f"pages/{view}.html").read_text()
    points = json.loads((ROOT / f"pages/data/trait_{view}.json").read_text())
    placements = json.loads(re.search(r"const PLACEMENTS = (.*);", html)[1])
    assert placements == pages.graph_placements(points, pages.load_match_table())
    direct = sum(node == trait for trait, (_, node, _) in placements.items())
    assert f"<strong>{direct} traits</strong> use their own graph data" in html
    assert f"For the <strong>other {len(points) - direct}</strong>" in html
    for curie in ("traitmech:000211", "traitmech:000212"):
        assert placements[curie] == ["Borrowed from broader trait", "METPO:1000188", "quality"]
