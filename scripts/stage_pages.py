"""Package the public website from tracked files. Run with --check or --out DIR."""

import argparse
import posixpath
import re
import shutil
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MOUNT = "/TraitMech/"
# Leave 50 MB for growth below the 1,000 MB Pages planning limit.
MAX_BYTES = 950_000_000
# The README also advertises the priority and QC dashboards.
REQUIRED = {
    "app/dashboard/priority.html",
    "app/dashboard/priority.json",
    "app/discussions/data.js",
    "app/discussions/index.html",
    "app/discussions/style.css",
    "app/discussions/theme-toggle.js",
    "dashboard/coverage.png",
    "dashboard/index.html",
    "index.html",
    "pages/browse.html",
    "pages/data/corpus_map.json",
    "pages/data/sequence_map.json",
    "pages/data/trait_graph.json",
    "pages/data/trait_umap.json",
    "pages/data/traits.json",
    "pages/index.html",
}


# Literal browser requests use the document's base, including in external scripts.
# Keep computed inputs in REQUIRED or the data attributes checked below.
SCRIPT_URL = re.compile(
    r"""(?:\bfetch(?:JSON)?\s*\(|\.(?:href|src)\s*=)\s*(["'`])([^"'`\\\r\n]+)\1(?=\s*[,);}]|\s*$)""",
    re.MULTILINE,
)


def script_urls(text):
    return [url for _, url in SCRIPT_URL.findall(text) if "${" not in url]


class Links(HTMLParser):
    """Check local page dependencies, including URLs supplied to the JS loaders."""

    def __init__(self, name: str, selected: set[str], scripts):
        super().__init__()
        self.name = name
        self.scripts = scripts
        self.inline = False
        self.selected = selected

    def handle_data(self, data):
        if self.inline:
            for url in script_urls(data):
                self.check(url)

    def handle_endtag(self, tag):
        if tag == "script":
            self.inline = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.inline = tag == "script" and not attrs.get("src")
        for key in ("href", "src", "action", "poster", "data-index", "data-source", "data-public-url"):
            if attrs.get(key):
                path = self.check(attrs[key])
                if tag == "script" and key == "src":
                    for url in self.scripts.get(path, ()):
                        self.check(url)
        identifiers = attrs.get("data-identifiers") or ""
        if identifiers.endswith(".json"):
            self.check(identifiers)
        if tag == "meta" and (attrs.get("http-equiv") or "").lower() == "refresh":
            self.check(attrs["content"].split("=", 1)[-1].strip())

    def check(self, value):
        parsed = urlsplit(value)
        if parsed.netloc and parsed.hostname != "culturebotai.github.io":
            return
        if parsed.scheme and parsed.scheme not in ("http", "https"):
            return
        path = unquote(parsed.path)
        if not path:
            return
        if path.startswith("/"):
            if not path.startswith(MOUNT):
                return
            path = path[len(MOUNT):]
        else:
            path = posixpath.join(posixpath.dirname(self.name), path)
        if not path or path.endswith("/"):
            path += "index.html"
        path = posixpath.normpath(path)
        if path not in self.selected:
            raise SystemExit(f"{self.name} needs unstaged file {path}")
        return path


def source(name: str) -> Path:
    file = ROOT / name
    if file.resolve() != file or not file.is_file():
        raise SystemExit(f"missing or linked site input {name}")
    return file


def stage(out: Path | None) -> None:
    raw = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    tracked = set(raw.decode().split("\0"))
    selected = {
        name for name in tracked
        if name.startswith("pages/") and not any(p.startswith(".") for p in name.split("/"))
    }
    if missing := REQUIRED - tracked:
        raise SystemExit(f"missing tracked site files {sorted(missing)}")
    selected.update(REQUIRED)
    scripts = {
        name: script_urls(source(name).read_text(encoding="utf-8"))
        for name in selected if name.endswith((".js", ".mjs"))
    }
    for name in sorted(selected):
        if name.endswith(".html"):
            parser = Links(name, selected, scripts)
            parser.feed(source(name).read_text(encoding="utf-8"))
            parser.close()

    total = sum(source(name).stat().st_size for name in selected)
    if total > MAX_BYTES:
        raise SystemExit(f"site exceeds budget ({total:,} > {MAX_BYTES:,} bytes)")
    if out is not None:
        if out.is_symlink():
            raise SystemExit("destination cannot be a symlink")
        out = out.resolve()
        if out.is_relative_to(ROOT):
            raise SystemExit("choose a new destination outside the repository")
        out.mkdir(exist_ok=False)
        for name in sorted(selected):
            dest = out / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source(name), dest)
        actual = {p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file()}
        if actual != selected or sum((out / n).stat().st_size for n in actual) != total:
            raise SystemExit("staged files differ from checked inputs")
    print(f"{len(selected):,} files, {total:,} of {MAX_BYTES:,} bytes")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--out", type=Path)
    stage(cli.parse_args().out)
