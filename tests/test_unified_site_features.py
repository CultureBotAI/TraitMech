"""Reader-facing features of the generated trait site."""

from __future__ import annotations

import hashlib
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from render_discussions_shell import render_shell  # noqa: E402
from render_trait_pages import (  # noqa: E402
    RESEARCH_PREVIEW_LINES,
    TRAITS_DIR,
    autolink,
    curie_url,
    research_answer,
    research_report,
    schema_reference,
    template_environment,
    write_html,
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
        self.scripts: list[str] = []
        self.tags: list[str] = []
        self._open: list[tuple[dict, list[str]]] = []
        self._footer = 0
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append(tag)
        if tag == "script" and "src" in attrs:
            self.scripts.append(attrs["src"])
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


# -------------------------------------------------------------- term_links --

@pytest.mark.parametrize("curie,expected", [
    ("MICRO:0000001", "https://purl.obolibrary.org/obo/MICRO_0000001"),
    ("rdfs:subClassOf", "https://www.w3.org/2000/01/rdf-schema#subClassOf"),
    ("GO:0008150", "https://amigo.geneontology.org/amigo/term/GO:0008150"),
    ("NCIT:C12345", "https://bioregistry.io/NCIT:C12345"),
    ("traitmech:000123", None),
    ("not a curie", None),
    ("UNSUPPORTED:1", None),
    ("X:<y>", None),
    ("", None),
])
def test_curie_resolver_map(curie, expected):
    assert curie_url(curie) == expected


def graph_with_groundings(*groundings):
    rows = [{"edge_id": f"edge-{i}", "source": f"node {i}", "source_grounding": grounding,
             "target": "trait", "target_grounding": None, "predicate": "affects",
             "predicate_id": "rdfs:subClassOf", "evidence": []}
            for i, grounding in enumerate(groundings, start=1)]
    return [{"title": "Mechanism", "evidence_rows": rows}]


def test_own_record_groundings_open_their_record_page():
    page_path = {"traitmech:000700": "traits/metabolism/other.html",
                 "METPO:1000059": "traits/upper/phenotype.html",
                 "traitmech:000001": "traits/ecology/example.html"}
    page = render_trait(
        {"identifier": "traitmech:000001"},
        graph_with_groundings("traitmech:000700", "METPO:1000059", "traitmech:000001",
                              "CHEBI:15377", "traitmech:999999", "NCIT:C1"),
        page_path=page_path)
    hrefs = page.hrefs()
    assert "../../traits/metabolism/other.html" in hrefs
    assert "../../traits/upper/phenotype.html" in hrefs
    # The page's own identifier resolves like its Identifier card, not to itself.
    assert "../../traits/ecology/example.html" not in hrefs
    assert YAML_URL in hrefs
    assert "https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:15377" in hrefs
    assert "https://bioregistry.io/NCIT:C1" in hrefs
    assert "https://www.w3.org/2000/01/rdf-schema#subClassOf" in hrefs
    # A local id with no record page stays visible but is not linked anywhere.
    assert "traitmech:999999" in page.plain_text()
    assert not any("999999" in href for href in hrefs)
    assert "#" not in hrefs


def test_kg_microbe_nodes_show_the_label_and_link_the_record():
    page = render_trait(
        {"identifier": "traitmech:000626"},
        kgm_match={"n_kgm_nodes": 1, "kgm_nodes": ["METPO:1000059"], "match_method": "parent_proxy"},
        parent_labels={"METPO:1000059": "phenotype"},
        page_path={"METPO:1000059": "traits/upper/phenotype.html"},
        node_dim_preview={})
    assert page.anchor("../../traits/upper/phenotype.html")[1] == "phenotype METPO:1000059"


def test_direct_metpo_node_resolves_to_the_authority_not_a_self_link():
    page = render_trait(
        {"identifier": "METPO:1004002"},
        kgm_match={"n_kgm_nodes": 1, "kgm_nodes": ["METPO:1004002"], "match_method": "direct_metpo"},
        parent_labels={"METPO:1004002": "animal pathogen"},
        page_path={"METPO:1004002": "traits/ecology/example.html"}, node_dim_preview={})
    assert page.anchor("https://w3id.org/metpo/1004002")[1] == "animal pathogen METPO:1004002"
    assert "../../traits/ecology/example.html" not in page.hrefs()


def test_cross_references_use_the_resolver_map():
    page = render_trait({"xrefs": ["MICRO:0000123", "GO:0009060"]})
    assert "https://purl.obolibrary.org/obo/MICRO_0000123" in page.hrefs()
    assert "https://amigo.geneontology.org/amigo/term/GO:0009060" in page.hrefs()


# ------------------------------------------------------- sibling Mech links --

VERIFIED_SIBLING_ROUTES = (
    "https://culturebotai.github.io/CultureMech/app/browser.html?q=",
    "https://culturebotai.github.io/MediaIngredientMech/browser.html?q=",
    "https://culturebotai.github.io/CommunityMech/browser.html?q=",
    "https://culturebotai.github.io/proteintraitsmech/browse.html?q=",
    "https://culturebotai.github.io/AntibioticMech/pages/browse.html?q=",
    "https://culturebotai.github.io/CellStructureMech/pages/browse.html?q=",
    "https://culturebotai.github.io/HabitatMech/pages/browse.html?q=",
    "https://culturebotai.github.io/NaturalProductMech/pages/browse.html?q=",
    "https://culturebotai.github.io/TaxonMech/pages/browse.html?q=",
    "https://culturebotai.github.io/TaxonMech/pages/taxon.html?id=NCBITaxon:",
    "https://culturebotai.github.io/PathwayMech/pages/browse.html?q=",
    "https://culturebotai.github.io/PathwayMech/pages/records/",
    "https://culturebotai.github.io/DUFMech/index.html?q=",
    "https://culturebotai.github.io/CMMMech/pages/browse.html?q=",
    "https://culturebotai.github.io/AIMech/pages/browse.html?q=",
)
# The footer's sibling-site links carry no query: each must be exactly a site
# root (all four answered HTTP 200 on 2026-10-25), as must the suite directory.
SIBLING_SITE_ROOTS = {
    "https://culturebotai.github.io/CultureMech/",
    "https://culturebotai.github.io/MediaIngredientMech/",
    "https://culturebotai.github.io/CommunityMech/",
    "https://culturebotai.github.io/proteintraitsmech/",
    "https://culturebotai.github.io/mechs/",
}
FLEET_URL = re.compile(r"https?://culturebotai\.github\.io/[^\s\"'<>)]*")


def unverified_sibling_urls(text: str) -> set[str]:
    return {url for url in FLEET_URL.findall(text)
            if not url.startswith("https://culturebotai.github.io/TraitMech/")
            and url not in SIBLING_SITE_ROOTS and not url.startswith(VERIFIED_SIBLING_ROUTES)}


def test_sibling_links_in_renderer_sources_use_verified_routes():
    sources = [*sorted(TEMPLATES.glob("*.html")),
               *(ROOT / "scripts" / name for name in (
                   "render_trait_pages.py", "trait_causal_graph.py", "render_discussions_shell.py"))]
    # The TaxonMech macro substitutes the entire CURIE, including the prefix.
    found = {str(path.relative_to(ROOT)): unverified_sibling_urls(
        path.read_text().replace("{{ tid }}", "NCBITaxon:562")) for path in sources}
    assert {path: urls for path, urls in found.items() if urls} == {}


def built_pages():
    return [*ROOT.glob("*.html"), *(ROOT / "pages").rglob("*.html"),
            *(ROOT / "app").rglob("*.html"), *(ROOT / "dashboard").rglob("*.html")]


def test_every_built_page_loads_scripts_from_this_site():
    site = "https://culturebotai.github.io/TraitMech/"
    for path in built_pages():
        page = site + path.relative_to(ROOT).as_posix()
        for src in Page(path.read_text()).scripts:
            url = urljoin(page, src)
            assert url.startswith(site), (path, src)
            assert (ROOT / urlsplit(url.removeprefix(site)).path).is_file(), (path, src)


def test_traits_load_the_published_dagre_only_for_graphs():
    trait = {"identifier": "traitmech:000001"}
    script = "../../dagre-0.8.5.min.js"
    assert script in render_trait(trait, graph_with_groundings("CHEBI:1")).scripts
    assert script not in render_trait(trait).scripts
    # SHA-256 of dist/dagre.min.js and LICENSE from the npm dagre 0.8.5 archive.
    for name, digest in {
        "dagre-0.8.5.min.js": "62eb9787ccfdbdf4148d4d99d31dbf9ee4770eafee81e637d759b52aac22cd51",
        "dagre-0.8.5.LICENSE.txt": "6a349742a6cb219d5a2fc8d0844f6d89a6efc62e20c664450d884fc7ff2d6015",
    }.items():
        assert hashlib.sha256((ROOT / "pages" / name).read_bytes()).hexdigest() == digest


def test_every_sibling_link_in_the_built_site_uses_a_verified_route():
    built = built_pages()
    assert {"index.html", "app/dashboard/priority.html", "dashboard/index.html",
            "app/discussions/index.html"} <= {p.relative_to(ROOT).as_posix() for p in built}
    assert len(built) > 1100
    emitted: set[str] = set()
    bad: dict[str, set[str]] = {}
    for path in built:
        text = path.read_text()
        emitted |= set(FLEET_URL.findall(text))
        if urls := unverified_sibling_urls(text):
            bad[str(path.relative_to(ROOT))] = urls
    assert bad == {}
    published = set((ROOT / "conf/taxonmech_published_ids.txt").read_text().splitlines())
    for url in emitted:
        if "/TaxonMech/pages/taxon.html?id=" in url:
            assert url.split("?id=")[1] in published
    # Not vacuous: the corpus does link sibling records, not only site roots.
    assert any("/TaxonMech/pages/taxon.html?id=NCBITaxon:" in url for url in emitted)
    assert any(url.startswith("https://culturebotai.github.io/PathwayMech/pages/records/")
               for url in emitted)


# ------------------------------------------------------------- schema_docs --

def test_schema_reference_documents_every_class_slot_and_enum():
    from linkml_runtime.utils.schemaview import SchemaView

    view = SchemaView(str(ROOT / "src/traitmech/schema/traitmech.yaml"))
    reference = schema_reference()
    assert [c["name"] for c in reference["classes"]][0] == "TraitRecord"
    assert {c["name"] for c in reference["classes"]} == set(view.all_classes())
    assert {e["name"] for e in reference["enums"]} == set(view.all_enums())
    record = next(c for c in reference["classes"] if c["name"] == "TraitRecord")
    induced = [slot.name for slot in view.class_induced_slots("TraitRecord")]
    assert [slot["name"] for slot in record["slots"]] == induced
    # Slots docs/SCHEMA.md never listed, so a hand-written page would be stale.
    for name in ("causal_graphs", "canonical_examples", "discussions", "datasets"):
        assert name in induced
    slots = {slot["name"]: slot for slot in record["slots"]}
    assert slots["identifier"]["required"] and slots["identifier"]["identifier"]
    assert slots["causal_graphs"]["multivalued"]
    assert slots["causal_graphs"]["ranges"] == [{"name": "CausalGraph", "kind": "class"}]
    status = next(e for e in reference["enums"] if e["name"] == "MappingStatusEnum")
    assert {"SEEDED", "PROPOSED", "REVIEWED", "DEPRECATED"} <= {v["text"] for v in status["permissible"]}


def render_schema_page() -> str:
    return template_environment().get_template("schema.html").render(
        title="LinkML schema", root="", schema=schema_reference(), gh_blob_base=GH,
        metpo_version="2026-06-12", generated_at="2026-10-25 00:00 UTC", total_traits=1,
        embedding_coverage_pct="100.0")


def test_schema_wraps_a_migration_pair_at_the_arrow():
    schema = {"classes": [], "enums": [{
        "name": "Example", "description": "OLD_VALUE→NEW_VALUE <note>",
        "source": "src/traitmech/schema/shared.yaml", "permissible": [],
    }]}
    html = template_environment().get_template("schema.html").render(
        schema=schema, root="", title="Schema", gh_blob_base=GH)
    assert "OLD_VALUE→<wbr>NEW_VALUE &lt;note&gt;" in html
    assert "src/<wbr>traitmech/<wbr>schema/<wbr>shared.yaml" in html


def test_schema_page_matches_the_committed_render_and_anchors_resolve(tmp_path):
    """pages/schema.html was written by a separate `just gen-pages` process, so equality
    above the footer (which carries the corpus stamp) is a cross-process check."""
    write_html(tmp_path / "schema.html", render_schema_page())
    html = (tmp_path / "schema.html").read_text()
    committed = (ROOT / "pages" / "schema.html").read_text()
    assert html.split("<footer")[0] == committed.split("<footer")[0]
    page = Page(html)
    assert {"class-TraitRecord", "class-CausalGraph", "enum-MappingStatusEnum"} <= page.ids
    internal = [href[1:] for href in page.hrefs() if href.startswith("#")]
    assert internal and set(internal) <= page.ids
    assert f"{GH}/src/traitmech/schema/traitmech.yaml" in page.hrefs()
    assert "BSD-3-Clause" in page.anchor(f"{GH}/LICENSE-CODE")[1]
    # Schema prose cites format examples ("e.g. PMID:12345678"); they are not references.
    assert "PMID:12345678" in page.plain_text()
    assert not any("pubmed.ncbi.nlm.nih.gov" in href for href in page.hrefs())


@pytest.mark.parametrize("template,root", [
    ("index.html", ""), ("browse.html", ""), ("schema.html", ""), ("map.html", ""),
    ("trait.html", "../../"), ("category.html", "../"),
])
def test_schema_link_is_visible_from_every_page_type(template, root):
    html = template_environment().get_template(template).render(**page_context(template, root))
    nav = Page(re.search(r"<nav.*?</nav>", html, re.S).group(0))
    assert nav.anchor(f"{root}schema.html")[1] == "Schema"
    assert f"{root}schema.html" in Page(html).footer_links


def page_context(template: str, root: str) -> dict:
    context = {"root": root, "title": "T", "total_traits": 1, "metpo_version": "2026-06-12",
               "generated_at": "2026-10-25 00:00 UTC", "embedding_coverage_pct": "100.0",
               "category_counts": {"ECOLOGY": 1}, "embedding_per_category": {}, "traits": [],
               "category": "ECOLOGY", "n_points": 0, "data_url": "data/x.json",
               "href_by_id": "{}", "graph_edges": "[]", "n_edges": 0}
    if template == "trait.html":
        context.update(trait={"label": "Example", "trait_category": "ECOLOGY"}, causal_graphs=[],
                       kgm_match={"n_kgm_nodes": 0}, parent_pages={}, parent_labels={})
    if template == "tree.html":
        context.update(tree_rows=[])
    if template == "schema.html":
        context.update(schema=schema_reference(), gh_blob_base=GH)
    return context


PAGE_TYPES = [("index.html", ""), ("browse.html", ""), ("category.html", "../"),
              ("trait.html", "../../"), ("map.html", ""), ("sequence-map.html", ""),
              ("umap.html", ""), ("graph.html", ""), ("schema.html", ""), ("tree.html", "")]


def test_tree_navigation_reaches_the_reference():
    page = template_environment().get_template("tree.html").render(tree_rows=[])
    assert Page(page).anchor("schema.html")[1] == "Schema"


@pytest.mark.parametrize("template,root", PAGE_TYPES)
def test_every_page_type_footer_states_the_repository_licences(template, root):
    page = Page(template_environment().get_template(template).render(**page_context(template, root)))
    assert LICENSE_LINKS <= set(page.footer_links)
    footer = page.footer()
    assert "Project data: CC BY 4.0." in footer
    assert "Code: BSD-3-Clause." in footer
    assert "Third-party source material keeps its own terms (licence scope)." in footer


def licence_terms() -> dict[str, str]:
    """The data and code licences as LICENSE names them, in the form a footer prints."""
    scope = (ROOT / "LICENSE").read_text()
    data = re.search(r"Project-authored data,.*?licensed under .*?\((CC-BY-(\d+\.\d+))\)\.\s+"
                     r"See LICENSE-DATA", scope, re.S)
    code = re.search(r"Project-authored code,.*?licensed under (\S+)\.\s+See LICENSE-CODE",
                     scope, re.S)
    assert data and code and "retain their own licenses" in scope
    # The scope file and the legal texts it points to must name the same licences.
    assert (ROOT / "LICENSE-DATA").read_text().startswith(f"Attribution {data.group(2)} International")
    assert (ROOT / "LICENSE-CODE").read_text().startswith(
        code.group(1).replace("-", " ", 1) + " License")
    return {"data": data.group(1).replace("-", " "), "code": code.group(1)}


@pytest.mark.parametrize("footer_source", ["base.html", "index.html", "tree.html", "discussions shell"])
def test_footer_licences_match_the_licence_files(footer_source):
    """The footer words are derived from the licence files, then read from a rendered footer."""
    terms = licence_terms()
    if footer_source == "discussions shell":
        # Keep the discussions shell's external licence deeds.
        html = (ROOT / "app/discussions/index.html").read_text()
        assert render_shell(html) == html
        page = Page(html)
        assert page.anchor("https://creativecommons.org/licenses/by/4.0/")[1] == terms["data"]
        assert page.anchor("https://opensource.org/licenses/BSD-3-Clause")[1] == terms["code"]
        assert "third-party source terms apply" in page.footer()
        return
    else:
        template, root = ("category.html", "../") if footer_source == "base.html" else (footer_source, "")
        html = template_environment().get_template(template).render(**page_context(template, root))
    page = Page(html)
    assert page.anchor(f"{GH}/LICENSE-DATA")[1] == terms["data"]
    assert page.anchor(f"{GH}/LICENSE-CODE")[1] == terms["code"]
    assert f"Project data: {terms['data']}." in page.footer()
    assert f"Code: {terms['code']}." in page.footer()


# -------------------------------------------------------------- responsive --

MAP_TEMPLATES = ["map.html", "sequence-map.html", "umap.html", "graph.html"]


@pytest.mark.parametrize("template", MAP_TEMPLATES)
def test_map_plot_scales_to_its_container(template):
    """A fixed-width SVG overflowed a 390 px viewport to 553 px (2026-10-25 review)."""
    source = (TEMPLATES / template).read_text()
    chain = re.search(r'append\("svg"\)(.*?);', source, re.S)
    assert chain, "plot SVG creation not found"
    assert '.attr("viewBox", "0 0 " + W + " " + H)' in chain.group(1)
    assert '.style("width", "100%")' in chain.group(1)
    assert '.style("height", "auto")' in chain.group(1)


def test_facet_sidebar_is_not_pinned_over_content_on_narrow_screens():
    """Stacked above the table or plot at 390 px, a sticky sidebar covered it while scrolling."""
    css = (TEMPLATES / "style.css").read_text()
    base = css.index(".facet-sidebar {\n  position: sticky;")
    override = re.search(r"@media \(max-width: 860px\) \{\s*\.facet-sidebar \{ position: static;", css)
    # Equal specificity, so the override only wins if it comes after the base rule.
    assert override and override.start() > base


@pytest.mark.parametrize("template", MAP_TEMPLATES)
def test_map_data_table_scrolls_in_a_named_focusable_region(template):
    html = template_environment().get_template(template).render(**page_context(template, ""))
    match = re.search(r'<div class="data-table-scroll"([^>]*)>', html)
    assert match
    attrs = match.group(1)
    assert 'role="region"' in attrs and 'tabindex="0"' in attrs and 'aria-label="' in attrs


def test_dashboard_table_regions_keep_words_intact():
    from render_qc_shell import RULE, render_shell as render_qc

    shared = '<style>body {overflow-wrap:anywhere}\n</style><div class="table-scroll">Coverage</div>'
    styled = render_qc(shared)
    assert RULE in styled and styled.replace(RULE, "") == shared
    assert render_qc(styled) == styled
    with pytest.raises(ValueError):
        render_qc(shared.replace("table-scroll", "changed"))
    published = (ROOT / "dashboard/index.html").read_text()
    assert render_qc(published) == published
    priority = (ROOT / "app/dashboard/priority.html").read_text()
    assert ".table-scroll{max-width:100%;overflow-x:auto;overflow-wrap:normal}" in priority


def test_discussion_references_keep_words_intact():
    css = (TEMPLATES / "discussions.css").read_text()
    assert "main, .sidebar { overflow-wrap:normal; }" in css
    assert ".card { overflow-x:auto; }" in css
    assert (ROOT / "app/discussions/style.css").read_text() == css


def test_not_found_recovery_does_not_depend_on_the_missing_address():
    import render_trait_pages as renderer

    html = renderer.render_not_found(template_environment())
    page = Page(html)
    assert "Page not found" in page.plain_text()
    assert "TraitRecords" not in html and "Corpus as of" not in html
    assert LICENSE_LINKS <= set(page.footer_links)
    for dest in ("index.html", "browse.html", "schema.html"):
        assert "/TraitMech/pages/" + dest in page.hrefs()
    assert 'action="/TraitMech/pages/browse.html"' in html
    assert 'name="q"' in html
    for target in re.findall(r'(?:href|src|action)="([^"]+)"', html):
        if not target.startswith(("https://", "#")):
            assert target.startswith("/TraitMech/pages/"), target
            assert (ROOT / target.removeprefix("/TraitMech/")).is_file(), target


def test_published_not_found_page_matches_the_template(tmp_path):
    import render_trait_pages as renderer

    generated = tmp_path / "404.html"
    write_html(generated, renderer.render_not_found(template_environment()))
    assert generated.read_bytes() == (ROOT / "404.html").read_bytes()


def assert_keyboard_skip(html: str):
    page = Page(html)
    attrs, label = page.anchors[0]
    assert label.startswith("Skip to "), label
    href = attrs["href"]
    assert href.startswith("#") and len(href) > 1
    assert html.count(f'id="{href[1:]}"') == 1
    main = re.search(r"<main\b[^>]*>", html).group()
    assert f'id="{href[1:]}"' in main and 'tabindex="-1"' in main
    first = re.search(r"<(?:a\s|button\b|input\b|select\b|textarea\b)[^>]*>", html)
    assert f'href="{href}"' in first.group()
    assert first.start() < html.index("<nav")


@pytest.mark.parametrize("template,root", PAGE_TYPES + [("404.html", "/TraitMech/pages/")])
def test_first_tab_skips_navigation(template, root):
    html = template_environment().get_template(template).render(**page_context(template, root))
    assert_keyboard_skip(html)


@pytest.mark.parametrize("name", [
    "app/discussions/index.html", "app/dashboard/priority.html", "dashboard/index.html",
])
def test_standalone_navigation_can_be_skipped(name):
    assert_keyboard_skip((ROOT / name).read_text())


def _schema_statuses():
    from linkml_runtime.utils.schemaview import SchemaView

    view = SchemaView(str(ROOT / "src/traitmech/schema/traitmech.yaml"))
    return {key: " ".join(value.description.split())
            for key, value in view.get_enum("MappingStatusEnum").permissible_values.items()}


def test_landing_explains_all_statuses_including_zero_counts():
    meanings = _schema_statuses()
    counts = {"PROPOSED": 7, "REVIEWED": 1}
    html = template_environment().get_template("index.html").render(
        **page_context("index.html", ""), status_meanings=meanings, status_counts=counts)
    page = Page(html)
    assert "Curation status" in page.plain_text()
    assert "schema.html#enum-MappingStatusEnum" in page.hrefs()
    for name, definition in meanings.items():
        n = counts.get(name, 0)
        unit = "record" if n == 1 else "records"
        assert f"{name} {n} {unit} {definition}" in page.plain_text()


@pytest.mark.parametrize("status", list(_schema_statuses()))
def test_status_disclosure_quotes_only_the_current_definition(status):
    meanings = _schema_statuses()
    page = render_trait({"mapping_status": status}, status_meanings=meanings)
    assert "summary" in page.tags
    assert "What this status means" in page.plain_text()
    assert "../../schema.html#enum-MappingStatusEnum" in page.hrefs()
    assert [key for key, text in meanings.items() if text in page.plain_text()] == [status]


def test_published_status_counts_match_current_records():
    from collections import Counter

    counts = Counter(yaml.safe_load(path.read_text())["mapping_status"]
                     for path in TRAITS_DIR.rglob("*.yaml"))
    meanings = _schema_statuses()
    assert counts and counts.keys() <= meanings.keys()
    landing = Page((ROOT / "pages/index.html").read_text()).plain_text()
    for name, definition in meanings.items():
        unit = "record" if counts[name] == 1 else "records"
        assert f"{name} {counts[name]} {unit} {definition}" in landing
