"""Apply the reviewed discussion dispositions. Run with uv from the repository root."""

import argparse
import csv
from pathlib import Path

import yaml

from traitmech.curate.curation_event import now_iso, record_curation_event
from traitmech.validation.write_validated import write_validated_trait

TABLE = Path(__file__).with_suffix(".tsv")


# These two prompts separate questions already present in the original text.
SEPARATE_PROMPTS = {
    "type-iig-rm-profile-interpretation-gap": "Which companion methyltransferases are required in the Type IIG systems discussed here?",
    "phd-doc-archaeal-antiviral-scope": "Taxon-specific UniProt protein examples remain to be curated in a follow-up mechanistic pass.",
}


def classify(record, row, timestamp):
    discussions = record["discussions"]
    original_id = row["discussion"]
    (item,) = (d for d in discussions if d["discussion_id"] == original_id)
    disposition = row["disposition"]
    if disposition not in {"curation", "resolved", "separate-question", "separate-todo"}:
        raise ValueError(f"Unknown disposition: {disposition}")

    if disposition.startswith("separate-"):
        question = disposition == "separate-question"
        new_id = original_id + ("-question" if question else "-curation")
        new_kind = "OPEN_QUESTION" if question else "CURATION_TODO"
        prompt = SEPARATE_PROMPTS[original_id]
        existing = next((d for d in discussions if d["discussion_id"] == new_id), None)
        if existing:
            if existing["kind"] != new_kind or existing["prompt"] != prompt:
                raise ValueError(f"Recheck the existing discussion {new_id}")
            return False
        if (item["kind"], item["status"]) != ("KNOWLEDGE_GAP", "OPEN"):
            raise ValueError(f"Recheck the disposition of {original_id}")
        discussions.append(
            dict(
                discussion_id=new_id,
                kind=new_kind,
                status="OPEN",
                prompt=prompt,
                notes=row["reason"],
                posed_by="codex",
                posed_date=timestamp[:10],
            )
        )
        if question:
            item["kind"] = "CURATION_TODO"
        return True

    if item["kind"] == "CURATION_TODO" and (
        disposition == "curation"
        or (item.get("resolution_note") == row["reason"] and item["status"] == "RESOLVED")
    ):
        return False
    if (item["kind"], item["status"]) != ("KNOWLEDGE_GAP", "OPEN"):
        raise ValueError(f"Recheck the disposition of {original_id}")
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
