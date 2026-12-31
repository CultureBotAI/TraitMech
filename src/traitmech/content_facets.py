"""Optional documentation sections in TraitMech's public trait records."""
from .claw_facets.facets import STATES, Facets

PROFILE = {"version": 1, "features": [
    {"key": "synonyms", "short": "Syn", "label": "Synonyms"},
    {"key": "xrefs", "short": "Xref", "label": "Cross-references"},
    {"key": "evidence", "short": "Ev", "label": "Trait evidence"},
]}


def template_context():
    return {
        "facets": Facets(PROFILE), "content_profile": PROFILE,
        "content_labels": {name: label for name, _, label in STATES.values()},
    }


def record_vector(trait):
    return "".join("+" if trait.get(f["key"]) else "-" for f in PROFILE["features"])
