"""Check offline against literal excerpts of the inventory cited by the records."""

import runpy
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
PIN = "afb0e5a8b466be53586b13266f5d38d98c3ac268"
INVENTORY = f"https://raw.githubusercontent.com/mdmparis/defense-finder-models/{PIN}/Liste_hmm_system.md"
EXCERPTS = (ROOT / "tests/fixtures/defensefinder-hmm-excerpts.txt").read_text(encoding="utf-8")


def inventory_quotes(value):
    if isinstance(value, list):
        for entry in value:
            yield from inventory_quotes(entry)
    elif isinstance(value, dict):
        if value.get("reference") == INVENTORY and "snippet" in value:
            yield value["snippet"]
        for entry in value.values():
            yield from inventory_quotes(entry)


@pytest.mark.parametrize("name,count", [("menshen", 3), ("olokun", 2), ("rosmerta", 2), ("shango", 3)])
def test_inventory_quotes_match_both_source_and_writer(name, count):
    path = ROOT / f"data/traits/genomics/{name}_system.yaml"
    record = yaml.safe_load(path.read_text(encoding="utf-8"))
    writer = runpy.run_path(str(ROOT / f"scripts/add_{name}_system_trait.py"))
    quotes = list(inventory_quotes(record))
    assert len(quotes) == count
    assert quotes == list(inventory_quotes(writer["RECORD"]))
    for quote in quotes:
        assert quote and quote in EXCERPTS
