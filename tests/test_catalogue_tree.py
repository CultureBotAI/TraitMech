"""The published tree preserves native record identity, categories and links."""

import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_tree_agrees_with_the_catalogue():
    site = ROOT / "pages"
    html = (site / "tree.html").read_text(encoding="utf-8")
    match = re.search(r'<script id="tree-records" type="application/json">(.*?)</script>', html, re.DOTALL)
    assert match
    rows = json.loads(match[1])
    indexed = {row["id"]: row for row in rows}
    assert len(indexed) == len(rows)
    assert len({row["url"] for row in rows}) == len(rows)
    assets = ROOT / "src/traitmech/templates/mech_tree"
    for name in ("mech-tree.js", "portable-adapter.js", "mech-tree.css"):
        assert (assets / name).read_text(encoding="utf-8").strip() in html
    sources = set()
    for source in (ROOT / "data/traits").rglob("*.yaml"):
        record = yaml.load(source.read_bytes(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
        identifier = record["identifier"]
        assert identifier not in sources
        sources.add(identifier)
        row = indexed[identifier]
        assert row["label"] == record["label"]
        assert row["categories"] == [record.get("trait_category") or "OTHER"]
        page = (site / row["url"]).read_text(encoding="utf-8")
        assert f'<p class="curie"><code>{identifier}</code>' in page
        assert [(edge["predicate"], edge["target"]) for edge in row["relations"]] == [
            ("parent_traits", target) for target in (record.get("parent_traits") or [])
        ]
        for edge in row["relations"]:
            target = edge["target"]
            if target in indexed:
                assert edge["label"] == indexed[target]["label"]
                assert edge["url"] is None
            else:
                assert edge["label"] == target
                assert edge["url"] is None or edge["url"].startswith(("https://", "http://"))
        assert row["group"] == (record.get("term_kind") or "Unassigned term kind")
    assert sources == indexed.keys()
