"""Apply the reviewed discussion dispositions. Run with uv from the repository root."""

import argparse
import csv
from pathlib import Path

import yaml

from traitmech.curate.curation_event import now_iso, record_curation_event
from traitmech.validation.write_validated import write_validated_trait

TABLE = Path(__file__).with_suffix(".tsv")


def classify(record, row, timestamp):
    (item,) = (d for d in record["discussions"] if d["discussion_id"] == row["discussion"])
    disposition = row["disposition"]
    if disposition not in {"curation", "resolved"}:
        raise ValueError(f"Unknown disposition: {disposition}")
    if item["kind"] == "CURATION_TODO":
        if (
            disposition == "curation"
            or item.get("resolution_note") == row["reason"]
            and item["status"] == "RESOLVED"
        ):
            return False
    if (item["kind"], item["status"]) != ("KNOWLEDGE_GAP", "OPEN"):
        raise ValueError(f"Recheck the disposition of {row['discussion']}")
    item["kind"] = "CURATION_TODO"
    if disposition == "resolved":
        item.update(status="RESOLVED", resolution_note=row["reason"], resolved_date=timestamp[:10])
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--apply", action="store_true", help="Write the changes (default: preview)."
    )
    args = parser.parse_args()
    timestamp = now_iso()
    with TABLE.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    by_id = {row["ID"]: row for row in rows}
    if len(rows) != len(by_id):
        raise ValueError("Expected one reviewed discussion per record")
    changes = []
    for path in sorted(Path("data/traits").rglob("*.yaml")):
        record = yaml.load(path.read_bytes(), Loader=yaml.CSafeLoader)
        row = by_id.pop(record["identifier"], None)
        if row and classify(record, row, timestamp):
            record_curation_event(
                record,
                curator="codex",
                action="CLASSIFY_DISCUSSION",
                changes=f"{row['discussion']} — {row['disposition']}. {row['reason']}",
                llm_assisted=True,
                timestamp=timestamp,
            )
            changes.append((path, record))
    if by_id:
        raise ValueError(f"Reviewed identifiers missing from corpus: {sorted(by_id)}")
    for path, record in changes:
        print(path)
        if args.apply:
            write_validated_trait(record, path)
    print(f"{len(changes)} record(s) {'changed' if args.apply else 'would change'}")


if __name__ == "__main__":
    main()
