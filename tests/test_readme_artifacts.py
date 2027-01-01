"""Keep the root README's artifact catalog complete as the repo grows."""

from __future__ import annotations

import re
import subprocess
from collections import Counter
from pathlib import Path

import pytest
import yaml


ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"


def readme_targets() -> set[str]:
    text = README.read_text(encoding="utf-8")
    return {
        target.split("#", 1)[0]
        for target in re.findall(r"\[[^]]*\]\(([^)]+)\)", text)
    }


def test_readme_links_every_artifact_collection() -> None:
    expected = {
        ".claude/commands/",
        ".claude/skills/",
        "app/",
        "conf/",
        "dashboard/",
        "data/embeddings/",
        "data/raw/",
        "data/traits/",
        "docs/",
        "history/README.md",
        "mappings/",
        "pages/",
        "prompts/",
        "proposals/README.md",
        "reports/",
        "research/traits/",
        "src/traitmech/schema/",
        "templates/trait_causal_graph_research.md",
    }

    missing = expected - readme_targets()
    assert not missing, f"README artifact collections missing links: {sorted(missing)}"


def test_readme_links_every_committed_report() -> None:
    result = subprocess.run(
        ["git", "ls-files", "reports"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    reports = {
        path
        for path in result.stdout.splitlines()
        if path != "reports/.gitkeep" and not path.startswith("reports/robot/")
    }

    missing = reports - readme_targets()
    assert not missing, f"README report catalog missing links: {sorted(missing)}"


def test_readme_corpus_table_matches_the_trait_artifacts() -> None:
    _check_corpus_counts(README.read_text(encoding="utf-8"))


def _check_corpus_counts(readme: str) -> None:
    actual: Counter[tuple[str, str]] = Counter()
    for path in (ROOT / "data" / "traits").glob("*/*.yaml"):
        text = path.read_text(encoding="utf-8")
        status_match = re.search(r"^mapping_status: (\w+)$", text, re.MULTILINE)
        assert status_match, f"{path.relative_to(ROOT)} has no mapping_status"

        category = path.parent.name.upper()
        actual[(category, status_match.group(1))] += 1
        actual[(category, "causal_graphs")] += int("\ncausal_graphs:" in text)
        actual[(category, "total")] += 1

    rows = re.findall(
        r"^\| ([A-Z_]+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$",
        readme,
        re.MULTILINE,
    )
    documented = {
        (category, key): value
        for category, reviewed, proposed, deprecated, graphs, total in rows
        for key, value in (
            ("REVIEWED", int(reviewed)),
            ("PROPOSED", int(proposed)),
            ("DEPRECATED", int(deprecated)),
            ("causal_graphs", int(graphs)),
            ("total", int(total)),
        )
    }

    assert {category for category, _ in documented} == {
        category for category, _ in actual
    }
    for key, value in documented.items():
        assert value == actual[key], f"README has {key}={value}, corpus has {actual[key]}"

    total_match = re.search(
        r"^\| \*\*TOTAL\*\* \| \*\*(\d+)\*\* \| \*\*(\d+)\*\* "
        r"\| \*\*(\d+)\*\* "
        r"\| \*\*(\d+)\*\* \| \*\*(\d+)\*\* \|$",
        readme,
        re.MULTILINE,
    )
    assert total_match, "README corpus table has no TOTAL row"
    count = sum(value for (_, key), value in actual.items() if key == "total")
    assert tuple(map(int, total_match.groups())) == (
        sum(value for (category, key), value in actual.items() if key == "REVIEWED"),
        sum(value for (category, key), value in actual.items() if key == "PROPOSED"),
        sum(value for (category, key), value in actual.items() if key == "DEPRECATED"),
        sum(value for (category, key), value in actual.items() if key == "causal_graphs"),
        count,
    )

    totals = re.findall(r"\b(\d[\d,]*)\s+curated TraitRecords\b", readme.replace("**", ""))
    assert totals, "README has no curated TraitRecords count"
    for total in totals:
        assert total in {str(count), f"{count:,}"}, (
            f"README says {total} curated TraitRecords, corpus has {count}"
        )


def test_readme_proposed_prose_matches_the_trait_artifacts() -> None:
    actual: Counter[str] = Counter()
    for path in (ROOT / "data" / "traits").glob("*/*.yaml"):
        record = yaml.safe_load(path.read_text(encoding="utf-8"))
        if record["mapping_status"] == "PROPOSED":
            actual[record["trait_category"].lower()] += 1

    text = " ".join(README.read_text(encoding="utf-8").split())
    match = re.search(
        r"`PROPOSED` records comprise (.*?), and [^,]*records are still `SEEDED`", text,
    )
    assert match, "README has no PROPOSED prose breakdown"
    counts = re.findall(r"(\d+) (?:newer )?([a-z_]+) records?", match.group(1))
    assert len(counts) == len(actual), "Use one numeric prose count per proposed category"
    documented = {category: int(count) for count, category in counts}
    assert documented == dict(actual), "README PROPOSED prose differs from the live corpus"


def test_stale_tree_total_fails_even_with_a_correct_table():
    text = README.read_text(encoding="utf-8")
    stale = re.sub(r"[\d,]+ curated TraitRecords", "9,999 curated TraitRecords", text)
    assert stale != text
    with pytest.raises(AssertionError, match="9,999 curated TraitRecords"):
        _check_corpus_counts(stale)
