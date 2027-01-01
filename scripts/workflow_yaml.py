"""Read GitHub Actions triggers from a parsed workflow."""


def workflow_triggers(document: dict):
    """PyYAML reads bare on as True. Prefer a literal key, even when null."""
    return document.get("on", document.get(True))
