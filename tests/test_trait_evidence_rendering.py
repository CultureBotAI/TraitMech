"""Citation visibility and escaping on the real detail-page template (#1623)."""

import hashlib
import sys
from html.parser import HTMLParser
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from render_trait_pages import reference_url, template_environment  # noqa: E402


class Page(HTMLParser):
    def __init__(self, html, evidence_only=False):
        super().__init__()
        self.tags = []
        self.text = []
        self.evidence_only = evidence_only
        self.in_evidence = False
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id") == "trait-evidence":
            self.in_evidence = True
        if not self.evidence_only or self.in_evidence:
            self.tags.append((tag, attrs))

    def handle_endtag(self, tag):
        if tag == "section":
            self.in_evidence = False

    def handle_data(self, data):
        if not self.evidence_only or self.in_evidence:
            self.text.append(data)


def render(trait, graphs=None, *, env=None):
    return (env or template_environment()).get_template("trait.html").render(
        trait={"label": "Test trait", "trait_category": "GENOMICS", **trait},
        causal_graphs=graphs or [], kgm_match={"n_kgm_nodes": 0},
        parent_pages={}, parent_labels={},
    )


def test_every_published_taxon_uses_the_matching_record_route():
    # Independently computed from the published route index. See the pin header.
    pin = ROOT / "conf/taxonmech_published_ids.txt"
    ids = [
        line for line in pin.read_text(encoding="utf-8").splitlines()
        if line and not line.startswith("#")
    ]
    rows = "".join(tid + "\n" for tid in ids).encode("ascii")
    assert hashlib.sha256(rows).hexdigest() == (
        "e982bac589a4bc29b508fe358b7888565c365ca172ca5fe2f63260a6e4f41731"
    )
    examples = [{"taxon_id": tid, "taxon_label": "Example"} for tid in ids]
    page = Page(render({"canonical_examples": examples}, [{"protein_example_rows": examples}]))
    links = [attrs.get("href", "") for tag, attrs in page.tags if tag == "a"]
    assert [url for url in links if "/TaxonMech/" in url] == [
        f"https://culturebotai.github.io/TaxonMech/pages/taxon.html?id={tid}" for tid in ids
    ] * 2


def test_canonical_examples_link_only_published_taxonmech_records_and_keep_ncbi():
    examples = [
        {"taxon_id": "NCBITaxon:562", "taxon_label": "A & B"},
        {"taxon_id": "NCBITaxon:1021"},  # absent from the pinned route index
        {"taxon_id": 'NCBITaxon:562&extra="bad"'},
        {"taxon_id": "other:562"},
        {"taxon_label": "No ID"},
    ]
    page = Page(render({"canonical_examples": examples}))
    links = [attrs["href"] for tag, attrs in page.tags if tag == "a" and "href" in attrs]
    assert [url for url in links if "/TaxonMech/" in url] == [
        "https://culturebotai.github.io/TaxonMech/pages/taxon.html?id=NCBITaxon:562"
    ]
    assert [url for url in links if "/Taxonomy/Browser/" in url] == [
        "https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=562",
        "https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=1021",
    ]
    assert all(text in "".join(page.text) for text in ("A & B", "No ID", "other:562"))


def example_links(tid, *, inject_pin=True):
    env = template_environment()
    if inject_pin and isinstance(tid, str):
        # A malformed pin must never bypass the viewer's input checks.
        env.globals["taxonmech_ids"] = frozenset({tid})
    example = {"taxon_id": tid, "taxon_label": "A & B"}
    page = Page(render(
        {"canonical_examples": [example]}, [{"protein_example_rows": [example]}], env=env,
    ))
    assert "".join(page.text).count("A & B") == 2
    return [
        attrs["href"] for tag, attrs in page.tags
        if tag == "a" and "href" in attrs
        and ("/TaxonMech/" in attrs["href"] or "/Taxonomy/Browser/" in attrs["href"])
    ]


@pytest.mark.parametrize("tid", [
    "NCBITaxon:0", "NCBITaxon:000562", "other:2&fake=1", "NCBITaxon:５６２",
    "NCBITaxon:562&x=1", "NCBITaxon:562#x", "NCBITaxon:1\n", "NCBITaxon:-1",
    "NCBITaxon: 1", "NCBITaxon:1?x", "other:2", 4, True, False, None, {}, [],
    'NCBITaxon:1"><img src=x>',
])
def test_invalid_taxon_never_links_in_either_table(tid):
    assert example_links(tid) == []


@pytest.mark.parametrize("digits", ["9007199254740992", "1" * 26])
def test_above_viewer_limit_keeps_only_ncbi_in_both_tables(digits):
    assert example_links("NCBITaxon:" + digits) == [
        f"https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id={digits}"
    ] * 2


def test_viewer_limit_is_inclusive_in_both_tables():
    assert example_links("NCBITaxon:9007199254740991") == [
        "https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=9007199254740991",
        "https://culturebotai.github.io/TaxonMech/pages/taxon.html?id=NCBITaxon:9007199254740991",
    ] * 2


def test_unpublished_protein_taxon_keeps_only_ncbi():
    assert example_links("NCBITaxon:559292", inject_pin=False) == [
        "https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=559292"
    ] * 2


VALID = [
    ("DOI:10.1073/pnas.2519643122", "https://doi.org/10.1073/pnas.2519643122"),
    ("doi:10.1002/(SICI)X;1#2?3%4", "https://doi.org/10.1002/(SICI)X;1%232%3F3%254"),
    ("PMID:41252147", "https://pubmed.ncbi.nlm.nih.gov/41252147/"),
    ("pmid:123", "https://pubmed.ncbi.nlm.nih.gov/123/"),
    ("https://example.org/data?a=1&b=2#source", "https://example.org/data?a=1&b=2#source"),
    ("http://example.org/data", "http://example.org/data"),
    ("HTTPS://example.org/data", "HTTPS://example.org/data"),
    ("https://[::1]:8080/data", "https://[::1]:8080/data"),
]


@pytest.mark.parametrize("reference,expected", VALID)
def test_citations_link_consistently_in_every_evidence_context(reference, expected):
    evidence = {"reference": reference, "snippet": "Exact source text", "notes": "Scope note"}
    trait = {
        "definition_source": reference, "evidence": [evidence],
        "canonical_examples": [{"reference": reference}],
        "discussions": [{"discussion_id": "gap", "evidence": [evidence]}],
    }
    graphs = [{
        "title": "Mechanism", "evidence_rows": [{"edge_id": "e1", "evidence": [evidence]}],
        "protein_example_rows": [{
            "uniprot_id": "UniProtKB:P0DW44", "taxon_id": "NCBITaxon:1761765",
            "evidence": [evidence],
        }],
    }]
    page = Page(render(trait, graphs))
    links = [attrs for tag, attrs in page.tags if tag == "a" and attrs.get("href") == expected]
    assert len(links) == 6
    assert all(attrs["rel"] == "nofollow noreferrer" for attrs in links)
    assert reference_url(reference) == expected


UNLINKED = [
    None, 42, "", "GO:0008150", "curator observation", "DOI:", "DOI:10.1/x",
    "DOI:10.1000/space here", "PMID:no-id", "PMID:123/other", "PMID:123?x=1",
    "javascript:alert(1)", "JaVaScRiPt:alert(1)", "data:text/html,<script>alert(1)</script>",
    "file:///tmp/source", "//example.org/path", "/relative/path", "https:",
    "https:///missing-host", "https://", "https://[bad", "https://example.org:bad",
    "https://example.org:99999", "https://user:password@example.org/",
    "https://good.example\\@evil.example/", "https://exa mple.org/",
    "https://example.org/\npath", "\tjavascript:alert(1)", "https://example.org/\x00x",
    'https://example.org/" onclick="alert(1)',
]


@pytest.mark.parametrize("reference", UNLINKED)
def test_unknown_or_unsafe_references_stay_unlinked(reference):
    assert reference_url(reference) is None
    page = Page(render({"evidence": [{"reference": reference}]}), evidence_only=True)
    assert not any(tag == "a" and attrs.get("href") == reference for tag, attrs in page.tags)
    assert not any(tag == "a" and attrs.get("href", "").lower().startswith(
        ("javascript:", "data:", "file:", "//")
    ) for tag, attrs in page.tags)
    if reference:
        assert str(reference) in "".join(page.text)


def test_long_url_breaks_leave_link_text_and_escaped_prose_intact():
    url = "https://example.org/" + "a" * 48 + "?x=1&y=2"
    notes = f"<img> See {url} and the citation key."
    page = Page(render({"evidence": [{"reference": url, "notes": notes}]}), evidence_only=True)
    assert notes in "".join(page.text)
    # Both the citation and its repetition in the note are linked.
    assert [attrs["href"] for tag, attrs in page.tags if tag == "a"] == [url, url]
    assert not any(tag == "img" for tag, _ in page.tags)
    assert sum(tag == "wbr" for tag, _ in page.tags) >= 2


def test_graph_free_evidence_is_visible_and_html_is_escaped():
    reference = "UNKNOWN:<img src=x onerror=alert(1)>"
    snippet = '<script>alert("snippet")</script> & literal source'
    notes = '<img src=x onerror=alert("notes")> & scope'
    page = Page(render({"evidence": [{"reference": reference, "snippet": snippet, "notes": notes}]}),
                evidence_only=True)
    assert any(attrs.get("id") == "trait-evidence" for _, attrs in page.tags)
    assert any(tag == "blockquote" for tag, _ in page.tags)
    assert all(value in "".join(page.text) for value in [reference, snippet, notes])
    assert not any(tag in {"script", "img"} for tag, _ in page.tags)
    assert not any(any(key.startswith("on") for key in attrs) for _, attrs in page.tags)


@pytest.mark.parametrize("evidence", [None, []])
def test_empty_evidence_does_not_create_a_section(evidence):
    assert 'id="trait-evidence"' not in render({"evidence": evidence})
    assert 'id="trait-evidence"' not in render({})


def test_optional_fields_can_be_absent_without_undefined_or_none_labels():
    html = render({"evidence": [{"reference": "PMID:123"}, {"notes": "Unlinked note"}]})
    page = Page(html)
    assert "Unlinked note" in "".join(page.text)
    assert not any(tag == "blockquote" for tag, _ in page.tags)
    assert "Undefined" not in html and ">None<" not in html


@pytest.mark.parametrize("slug", ["lamassu_type_i_system", "lamassu_type_ii_system"])
def test_lamassu_regression_preserves_all_stored_evidence(slug):
    trait = yaml.safe_load((ROOT / f"data/traits/genomics/{slug}.yaml").read_text())
    page = Page(render(trait))
    text = "".join(page.text)
    links = {attrs.get("href") for tag, attrs in page.tags if tag == "a"}
    for evidence in trait["evidence"]:
        assert reference_url(evidence["reference"]) in links
        assert evidence["snippet"] in text
        if evidence.get("notes"):
            assert evidence["notes"] in text
