"""Check TraitMech card metadata against every native YAML and detail page, fleet #663, 2026-12-12.

Use --counts-only before selecting catalogue facets. Otherwise verify the generated catalogue.
"""
import argparse
from collections import Counter
from functools import partial
from html.parser import HTMLParser
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
FIELDS = ("synonyms", "xrefs", "evidence")


class Catalogue(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = {}
        self.pending = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "tr" and "data-content-vector" in attrs:
            self.pending = (attrs["data-content-vector"], {})
        if self.pending and tag == "a":
            self.rows[attrs["href"]] = self.pending
        if self.pending and "data-feature" in attrs:
            self.pending[1][attrs["data-feature"]] = attrs["data-state"]

    def handle_endtag(self, tag):
        if tag == "tr":
            self.pending = None


def check_browser(url, expected):
    from playwright.sync_api import expect, sync_playwright

    with sync_playwright() as runner:
        browser = runner.chromium.launch(channel="chrome")
        for width in (320, 390, 1280):
            page = browser.new_page(viewport={"width": width, "height": 850})
            errors = []
            page.on("pageerror", lambda error, seen=errors: seen.append(str(error)))
            page.goto(url + "?from=test#record-table")
            panel = page.locator("#content-filters")
            panel.locator("summary").focus()
            page.keyboard.press("Enter")
            rows = page.locator("#record-table tbody tr:visible")

            def verify(criteria, scope=None, rows=rows, page=page):
                pool = expected.keys() if scope is None else scope
                wanted = {path for path in pool if all(expected[path][i] == mark for i, mark in criteria.items())}
                expect(page.locator("#record-count")).to_have_text(f"{len(wanted)} of {len(pool)} records shown")
                paths = rows.evaluate_all("rs => rs.map(r => r.querySelector('a').getAttribute('href'))")
                paths = [path.removeprefix("../") for path in paths]
                assert set(paths) == wanted

            for i, field in enumerate(FIELDS):
                select = panel.locator(f'[name="content-{field}"]')
                for name, mark in (("present", "+"), ("missing", "-")):
                    select.select_option(name)
                    verify({i: mark})
                select.select_option("")
            panel.locator('[name="content-evidence"]').select_option("present")
            panel.locator('[name="content-xrefs"]').select_option("missing")
            page.select_option("#record-sort", "label-desc")
            verify({2: "+", 1: "-"})
            page.reload()
            verify({2: "+", 1: "-"})
            rows.first.locator("a").click()
            expect(page.locator("#trait-evidence")).to_be_visible()
            page.go_back()
            verify({2: "+", 1: "-"})
            page.fill("#record-query", "no-such-trait")
            expect(page.locator("#record-empty")).to_be_visible()
            page.locator("#record-filters [type=reset]").click()
            verify({})
            page.goto(url + "?content-evidence=unassessed")
            expect(page.locator("#record-empty")).to_be_visible()
            clear = page.locator("#facet-clear-btn")
            if clear.is_visible():
                clear.click()
            else:
                page.locator("#record-filters [type=reset]").click()
            verify({})
            expect(panel.locator('[name="content-evidence"] option[value="unassessed"]')).to_have_count(0)
            page.goto(url + "?content-evidence=unassessed")
            panel.locator('[name="content-evidence"]').select_option("present")
            verify({2: "+"})
            expect(panel.locator('[name="content-evidence"] option[value="unassessed"]')).to_have_count(0)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            scope_path = next(iter(expected)).split("/")[1]
            candidates = {path for path in expected if path.split("/")[1] == scope_path}
            scoped_link = page.locator(f'a[href="category/{scope_path}.html"]').first
            scoped_link.click()
            page.goto(page.url + "?content-xrefs=missing")
            verify({1: "-"}, candidates)
            assert not errors, errors
            page.close()
        degraded = browser.new_page()
        degraded.route("**/record-facets.js", lambda route: route.abort())
        degraded.goto(url + "?content-evidence=present&from=retry")
        expect(degraded.locator("#content-unavailable")).to_be_visible()
        expect(degraded.locator("#record-count")).to_contain_text("Results unavailable")
        expect(degraded.locator("#record-table tbody tr:visible")).to_have_count(0)
        degraded.fill("#record-query", "no-such-trait")
        expect(degraded.locator("#record-count")).to_contain_text("Results unavailable")
        assert "content-evidence=present" in degraded.url
        degraded.locator("#record-filters [type=reset]").click()
        expect(degraded.locator("#record-table tbody tr:visible")).to_have_count(len(expected))
        expect(degraded.locator("#record-empty")).to_be_hidden()
        assert "content-evidence" not in degraded.url and "from=retry" in degraded.url
        degraded.fill("#record-query", "no-such-trait")
        expect(degraded.locator("#record-empty")).to_be_visible()
        degraded.locator("#record-filters [type=reset]").click()
        def interfere(before, after, route):
            response = route.fetch()
            markup = response.text()
            assert before in markup
            route.fulfill(response=response, body=markup.replace(before, after, 1))

        for selector, old, new in [
            ("profile", 'id="content-profile" type="application/json">', 'id="content-profile" type="application/json">bad'),
            ("control", 'data-content-filter="evidence"', 'data-unavailable-filter="evidence"'),
            ("vector", 'data-content-vector="', 'data-content-vector="invalid'),
        ]:
            broken = browser.new_page()
            broken.route("**/browse.html*", partial(interfere, old, new))
            broken.goto(url + "?content-evidence=present&from=" + selector)
            expect(broken.locator("#record-count")).to_contain_text("Results unavailable")
            expect(broken.locator("#record-table tbody tr:visible")).to_have_count(0)
            broken.locator("#record-filters [type=reset]").click()
            expect(broken.locator("#record-table tbody tr:visible")).to_have_count(len(expected))
            assert "content-evidence" not in broken.url and "from=" + selector in broken.url
            broken.close()
        for history_write in ("undefined", "() => { throw new DOMException('Denied', 'SecurityError'); }"):
            for reset in ("#record-filters [type=reset]", "#facet-clear-btn"):
                restricted = browser.new_page(viewport={"width": 1280, "height": 850})
                errors = []
                restricted.on("pageerror", lambda error, seen=errors: seen.append(str(error)))
                restricted.add_init_script("history.replaceState = " + history_write)
                restricted.route("**/record-facets.js", lambda route: route.abort())
                restricted.goto(url + "?content-evidence=present")
                visible = restricted.locator("#record-table tbody tr:visible")
                expect(restricted.locator("#record-count")).to_contain_text("Results unavailable")
                expect(visible).to_have_count(0)
                restricted.locator(reset).click()
                expect(visible).to_have_count(len(expected))
                restricted.fill("#record-query", "no-such-trait")
                expect(restricted.locator("#record-empty")).to_be_visible()
                assert not errors, errors
                restricted.close()
        offline = browser.new_page(java_script_enabled=False)
        offline.goto(url)
        assert offline.locator(".mech-content-strip[aria-label]").count() == len(expected)
        offline.locator("#record-table tbody tr a").first.click()
        expect(offline.locator("h1").first).to_be_visible()
        browser.close()


def load_expected():
    result = {}
    data = ROOT / "data/traits"
    for path in data.rglob("*.yaml"):
        record = yaml.load(path.read_bytes(), Loader=yaml.CSafeLoader)
        detail_path = "traits/" + str(path.relative_to(data).with_suffix(".html"))
        result[detail_path] = "".join("+" if record.get(key) else "-" for key in FIELDS)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--counts-only", action="store_true")
    parser.add_argument("--url", help="Exercise the served catalogue in Chrome")
    args = parser.parse_args()
    expected = load_expected()
    print(len(expected), "records")
    for i, key in enumerate(FIELDS):
        print(key, dict(Counter(vector[i] for vector in expected.values())))
    if args.counts_only:
        return
    parsed = Catalogue()
    parsed.feed((ROOT / "pages/browse.html").read_text())
    assert parsed.rows.keys() == expected.keys()
    for path, code in expected.items():
        vector, cells = parsed.rows[path]
        assert code == vector and cells == {
            key: "present" if v == "+" else "missing" for key, v in zip(FIELDS, code, strict=True)
        }, path
        html = (ROOT / "pages" / path).read_text()
        for i, marker in enumerate(('<ul class="synonyms">', '<ul class="xrefs">', 'id="trait-evidence"')):
            assert (marker in html) == (code[i] == "+"), path
    if args.url:
        check_browser(args.url, expected)


if __name__ == "__main__":
    main()
