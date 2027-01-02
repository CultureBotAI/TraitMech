"""Reader-facing features of the generated trait site."""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from render_trait_pages import (  # noqa: E402
    RESEARCH_PREVIEW_LINES,
    TRAITS_DIR,
    autolink,
    research_answer,
    research_report,
    template_environment,
)

TEMPLATES = ROOT / "src" / "traitmech" / "templates"
GH = "https://github.com/CultureBotAI/TraitMech/blob/main"
LICENSE_LINKS = {f"{GH}/LICENSE-DATA", f"{GH}/LICENSE-CODE", f"{GH}/LICENSE"}
YAML_URL = f"{GH}/data/traits/ecology/example.yaml"


class Page(HTMLParser):
    """Anchors with their text, footer text and anchors, and visible text."""

    def __init__(self, html: str):
        super().__init__(convert_charrefs=True)
        self.anchors: list[tuple[dict, str]] = []
        self.footer_links: list[str] = []
        self.footer_text: list[str] = []
        self.text: list[str] = []
        self.ids: set[str] = set()
        self.tags: list[str] = []
        self._open: list[tuple[dict, list[str]]] = []
        self._footer = 0
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append(tag)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "footer":
            self._footer += 1
        if tag == "a":
            self._open.append((attrs, []))
            if self._footer:
                self.footer_links.append(attrs.get("href", ""))

    def handle_endtag(self, tag):
        if tag == "a" and self._open:
            attrs, text = self._open.pop()
            self.anchors.append((attrs, " ".join("".join(text).split())))
        if tag == "footer":
            self._footer -= 1

    def handle_data(self, data):
        self.text.append(data)
        for _, text in self._open:
            text.append(data)
        if self._footer:
            self.footer_text.append(data)

    def hrefs(self) -> list[str]:
        return [attrs.get("href", "") for attrs, _ in self.anchors]

    def anchor(self, href: str) -> tuple[dict, str]:
        matches = [(attrs, text) for attrs, text in self.anchors if attrs.get("href") == href]
        assert matches, f"no anchor to {href}"
        return matches[0]

    def plain_text(self) -> str:
        return " ".join("".join(self.text).split())

    def footer(self) -> str:
        return " ".join("".join(self.footer_text).split())


def render_trait(trait: dict, graphs=None, **context) -> Page:
    values = {
        "causal_graphs": graphs or [], "kgm_match": {"n_kgm_nodes": 0},
        "parent_pages": {}, "parent_labels": {}, "root": "../../",
        "yaml_blob_url": YAML_URL, **context,
    }
    return Page(template_environment().get_template("trait.html").render(
        trait={"label": "Example", "trait_category": "ECOLOGY", **trait}, **values,
    ))


# ---------------------------------------------------------------- evidence --

LINKED_TOKENS = [
    ("See PMID:40891913.", "https://pubmed.ncbi.nlm.nih.gov/40891913/", "PMID:40891913"),
    ("from PMID 12345;", "https://pubmed.ncbi.nlm.nih.gov/12345/", "PMID 12345"),
    ("full text PMC2983100.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2983100/", "PMC2983100"),
    ("(DOI:10.1128/mBio.00390-21).", "https://doi.org/10.1128/mBio.00390-21",
     "DOI:10.1128/mBio.00390-21"),
    ("cited as doi 10.3389/fmicb.2021.705326, here", "https://doi.org/10.3389/fmicb.2021.705326",
     "doi 10.3389/fmicb.2021.705326"),
    ("quote :ref{doi=10.1101/2023.03.28.534373} end", "https://doi.org/10.1101/2023.03.28.534373",
     "doi=10.1101/2023.03.28.534373"),
    ("bare 10.1371/journal.pbio.3002726.s002) here", "https://doi.org/10.1371/journal.pbio.3002726.s002",
     "10.1371/journal.pbio.3002726.s002"),
    ("pdf at https://example.org/a/Leveau2008.pdf.", "https://example.org/a/Leveau2008.pdf",
     "https://example.org/a/Leveau2008.pdf"),
    ("(https://en.wikipedia.org/wiki/Foo_(bar))", "https://en.wikipedia.org/wiki/Foo_(bar)",
     "https://en.wikipedia.org/wiki/Foo_(bar)"),
    ("q https://example.org/?a=1&b=2 end", "https://example.org/?a=1&b=2", "https://example.org/?a=1&b=2"),
]


@pytest.mark.parametrize("text,href,label", LINKED_TOKENS)
def test_autolink_links_reference_tokens_and_keeps_surrounding_text(text, href, label):
    page = Page(str(autolink(text)))
    attrs, anchor_text = page.anchor(href)
    assert anchor_text == label
    assert attrs["rel"] == "nofollow noreferrer"
    # The text a reader sees is unchanged: only the token became an anchor.
    assert page.plain_text() == " ".join(text.split())


UNLINKED_TEXT = [
    "javascript:alert(1)", "data:text/html,<b>x</b>", "https://user:pw@evil.example/",
    "https://", "version v10.1234/abc", "PMID:not-a-number", "see doi.org/10.1038/x",
    "ftp://example.org/file", "PMC12 is too short",
]


@pytest.mark.parametrize("text", UNLINKED_TEXT)
def test_autolink_leaves_unsafe_or_non_reference_text_unlinked(text):
    page = Page(str(autolink(text)))
    assert page.anchors == []
    assert page.plain_text() == " ".join(text.split())


def test_autolink_escapes_markup_and_cannot_break_out_of_the_attribute():
    html = str(autolink('<script>alert(1)</script> https://example.org/x" onclick="alert(2) &'))
    page = Page(html)
    assert "script" not in page.tags
    assert page.hrefs() == ["https://example.org/x"]
    assert not any(key.startswith("on") for attrs, _ in page.anchors for key in attrs)
    assert "<script>alert(1)</script>" in page.plain_text()
    assert autolink(None) == "" and str(autolink(42)) == "42"


MARKDOWN_TOKENS = [
    # Link syntax: the text and the target are each linked, and neither takes "](".
    ("[10.1038/nrmicro2166](https://doi.org/10.1038/nrmicro2166)",
     ["https://doi.org/10.1038/nrmicro2166", "https://doi.org/10.1038/nrmicro2166"]),
    ("[https://example.org/x](https://example.org/x)",
     ["https://example.org/x", "https://example.org/x"]),
    # Bold and inline code close the token; the marks stay visible text.
    ("**10.1099/ijs.0.003251-0**", ["https://doi.org/10.1099/ijs.0.003251-0"]),
    ("`10.1146/annurev-cellbio-101011-155745`",
     ["https://doi.org/10.1146/annurev-cellbio-101011-155745"]),
    ("see **https://example.org/y**, and `https://example.org/z`",
     ["https://example.org/y", "https://example.org/z"]),
]


PARENTHESISED_TOKENS = [
    # A ")" that closes no "(" opened inside the token ends it, and scanning
    # resumes there, so a second URL joined without whitespace is its own (#2033).
    ("(https://a.example/x)-(https://b.example/y)",
     ["https://a.example/x", "https://b.example/y"]),
    ("see (https://a/x), (https://b/y)", ["https://a/x", "https://b/y"]),
    # Parentheses opened inside the token are part of it.
    ("see https://en.wikipedia.org/wiki/Foo_(bar) for more",
     ["https://en.wikipedia.org/wiki/Foo_(bar)"]),
    ("(see 10.1016/0005-2744(70)90044-4)", ["https://doi.org/10.1016/0005-2744(70)90044-4"]),
]


@pytest.mark.parametrize("text,hrefs", PARENTHESISED_TOKENS)
def test_autolink_ends_a_token_at_a_parenthesis_it_never_opened(text, hrefs):
    page = Page(str(autolink(text)))
    assert page.hrefs() == hrefs
    assert page.plain_text() == text


@pytest.mark.parametrize("text,hrefs", MARKDOWN_TOKENS)
def test_autolink_stops_at_markdown_syntax(text, hrefs):
    """Research previews are Markdown, and its marks are not part of a DOI or URL (#2022)."""
    page = Page(str(autolink(text)))
    assert page.hrefs() == hrefs
    assert page.plain_text() == text


def test_research_preview_links_carry_no_markdown_debris():
    """Every rendered preview, including the four whose DOI links were broken (#2022)."""
    debris = re.compile(r"%5D|%5B|%2A|%60|\]\(|[*`\]]$")
    hrefs: list[str] = []
    previews = 0
    for path in sorted(TRAITS_DIR.glob("*/*.yaml")):
        report = research_report(path.parent.name, path.stem)
        if report is None:
            continue
        preview = "\n".join(research_answer(report.read_text())[:RESEARCH_PREVIEW_LINES])
        hrefs += Page(str(autolink(preview))).hrefs()
        previews += 1
    assert previews > 300
    assert [href for href in hrefs if debris.search(href)] == []
    for doi in ("10.1038/nrmicro2166", "10.1099/ijs.0.003251-0", "10.3390/biom10040550",
                "10.1146/annurev-cellbio-101011-155745"):
        assert f"https://doi.org/{doi}" in hrefs


def test_free_text_references_link_in_every_record_context():
    """Each surface the 2026-10-25 review found carrying plain-text references."""
    trait = {
        "synonyms": [{"synonym_text": "biofilm-forming", "synonym_type": "RELATED_SYNONYM",
                      "source": "DOI:10.1038/nrmicro.2016.94"}],
        "evidence": [{"reference": "PMID:1", "snippet": "verbatim https://example.org/snippet",
                      "notes": "Full text PMC2983100."}],
        "curation_history": [{"timestamp": "2026-10-01T00:00:00Z", "action": "UPDATE",
                              "changes": "Added PMID:40891913 as support."}],
        "canonical_examples": [{"taxon_label": "Bacillus subtilis", "taxon_id": "NCBITaxon:1423",
                                "note": "See DOI:10.1128/AEM.02483-09."}],
        "discussions": [{"discussion_id": "gap-1", "prompt": "Why?",
                         "rationale": "Raised by doi:10.1093/ismejo/wrag201",
                         "notes": "Scan sentence from PMID:42039744."}],
    }
    graphs = [{"title": "Mechanism", "description": "After :ref{doi=10.1101/2023.03.28.534373}",
               "evidence_rows": [{"edge_id": "edge-1", "source": "a", "target": "b",
                                  "description": "See https://example.org/edge",
                                  "evidence": [{"reference": "PMID:2",
                                                "notes": "PMID 777 discusses it"}]}]}]
    page = render_trait(trait, graphs, curation_sessions=[{
        "session": {"timestamp": "2026-10-02T00:00:00Z", "actors": [{"name": "codex"}]},
        "events": [{"type": "UPDATE", "summary": "Checked https://example.org/session",
                    "details": "Compared with PMID:31"}],
        "source_url": f"{GH}/history/records/x/y.yaml"}])
    hrefs = set(page.hrefs())
    for expected in [
        "https://doi.org/10.1038/nrmicro.2016.94",        # synonym source
        "https://example.org/snippet",                    # evidence snippet
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC2983100/",  # evidence notes
        "https://pubmed.ncbi.nlm.nih.gov/40891913/",      # curation history
        "https://doi.org/10.1128/AEM.02483-09",           # canonical example note
        "https://doi.org/10.1093/ismejo/wrag201",         # discussion rationale
        "https://pubmed.ncbi.nlm.nih.gov/42039744/",      # discussion provenance
        "https://doi.org/10.1101/2023.03.28.534373",      # graph description directive
        "https://example.org/edge",                       # edge description
        "https://pubmed.ncbi.nlm.nih.gov/777/",           # edge evidence notes
        "https://example.org/session",                    # session summary
        "https://pubmed.ncbi.nlm.nih.gov/31/",            # session details
    ]:
        assert expected in hrefs, expected


def test_real_synonym_source_from_the_review_is_linked():
    trait = yaml.safe_load((ROOT / "data/traits/ecology/biofilm_formation.yaml").read_text())
    sources = [s["source"] for s in trait["synonyms"] if str(s.get("source", "")).startswith("DOI:")]
    assert "DOI:10.1038/nrmicro.2016.94" in sources
    html = template_environment().get_template("trait.html").render(
        trait=trait, causal_graphs=[], kgm_match={"n_kgm_nodes": 0},
        parent_pages={}, parent_labels={}, root="../../")
    # The same DOI is also cited elsewhere on this page, so look inside the card.
    synonyms = Page(re.search(r'<ul class="synonyms">.*?</ul>', html, re.S).group(0))
    assert synonyms.anchor("https://doi.org/10.1038/nrmicro.2016.94")[1] == "DOI:10.1038/nrmicro.2016.94"


def test_autolink_keeps_the_breaks_in_a_long_address_out_of_its_target():
    url = "https://example.org/long-path-component-that-exceeds-a-phone-card"
    html = str(autolink("See " + url))
    assert "<wbr>" in html
    assert Page(html).anchor(url)[1] == url
