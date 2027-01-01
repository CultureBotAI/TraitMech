"""The Druantia III writer must preserve later reviews of the parent."""

import sys
from pathlib import Path
from unittest.mock import patch

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import add_druantia_iii_system_trait as writer  # noqa: E402


def test_replay_preserves_reviewed_parent():
    assert writer.build_parent() == yaml.safe_load(writer.DRUANTIA_PARENT.read_text())


@pytest.mark.parametrize("field", ["prompt", "rationale"])
def test_replay_refuses_unknown_wording(field):
    parent = yaml.safe_load(writer.DRUANTIA_PARENT.read_text())
    discussion = next(
        item for item in parent["discussions"]
        if item["discussion_id"] == "druantia-subtype-mechanism-gap"
    )
    discussion[field] += " Unexpected edit."
    with patch.object(writer, "DRUANTIA_PARENT") as path:
        path.read_text.return_value = yaml.safe_dump(parent)
        with pytest.raises(SystemExit, match=f"unexpected Druantia subtype discussion {field}"):
            writer.build_parent()
