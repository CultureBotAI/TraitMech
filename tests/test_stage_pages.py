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
