"""Exercise publication with a tiny tracked file set and a real staging directory."""

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from scripts import stage_pages as pages


class TestStagePages(TestCase):
    def stage(self, files):
        with TemporaryDirectory() as folder:
            folder = Path(folder).resolve()
            root, out = folder / "source", Path(folder) / "public"
            for name, content in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)
            tracked = "\0".join(files).encode()
            with (
                patch.object(pages, "ROOT", root),
                patch.object(pages.subprocess, "check_output", return_value=tracked),
            ):
                pages.stage(out)
            return {p.relative_to(out).as_posix(): p.read_bytes() for p in out.rglob("*") if p.is_file()}

    def test_keep_standalone_dashboard_data_and_discussion_script(self):
        files = dict.fromkeys(pages.REQUIRED, b"")
        files["app/dashboard/priority.json"] = b"[]"
        files["app/discussions/theme-toggle.js"] = b"// theme"
        self.assertEqual(self.stage(files), files)

    def test_download_checks_target_not_suggested_name(self):
        files = dict.fromkeys(pages.REQUIRED, b"")
        files["pages/index.html"] = b'<a download="copy.csv" href="table.csv?v=1">Data</a>'
        with self.assertRaisesRegex(SystemExit, "table.csv"):
            self.stage(files)
        files["pages/table.csv"] = b"id"
        self.assertEqual(self.stage(files), files)

    def test_inline_fetch_outside_public_tree(self):
        files = dict.fromkeys(pages.REQUIRED, b"")
        files["data/private.json"] = b"{}"
        files["pages/index.html"] = b'<script>fetch("../data/private.json", {cache: "reload"})</script>'
        with self.assertRaisesRegex(SystemExit, "data/private.json"):
            self.stage(files)

    def test_external_script_fetch_resolves_from_the_document(self):
        files = dict.fromkeys(pages.REQUIRED, b"")
        files["pages/sub/view.html"] = b'<script src="../loader.js"></script>'
        files["pages/loader.js"] = b"fetch('result.json#x'); fetch('https://example.org/api');"
        files["pages/result.json"] = b"[]"
        with self.assertRaisesRegex(SystemExit, "sub/result.json"):
            self.stage(files)
        files["pages/sub/result.json"] = b"[]"
        self.assertEqual(self.stage(files), files)

    def test_script_download_missing_from_staged_files(self):
        files = dict.fromkeys(pages.REQUIRED, b"")
        files["pages/index.html"] = b'<script>a.href = "results.tsv"; a.download = "local.tsv";</script>'
        with self.assertRaisesRegex(SystemExit, "results.tsv"):
            self.stage(files)
        files["pages/results.tsv"] = b"id"
        self.assertEqual(self.stage(files), files)
