import json
import stat
import tempfile
import unittest
import warnings
import zipfile
from pathlib import Path

import prepare_release as p

HTML = '<!doctype html><html lang="pt-BR"><head><title>T</title></head><body><nav data-simple-nav="true"></nav><div id="tool-grid"></div></body></html>'


class ArchiveTests(unittest.TestCase):
    def make_archive(self, directory, entries):
        path = directory / "test.zip"
        with zipfile.ZipFile(path, "w") as z:
            for name, data in entries:
                z.writestr(name, data)
        return path

    def test_prepare_keeps_assets_and_adds_overlay(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            archive = self.make_archive(root, [("index.html", HTML), ("assets/a.js", "console.log('ok')"), ("other.html", "<html><head></head><body>untouched</body></html>")])
            out = root / "out"
            self.assertEqual(p.prepare(archive, out), 1)
            text = (out / "index.html").read_text()
            self.assertIn("data-zentra-theme", text)
            self.assertIn('id="tool-grid"', text)
            self.assertIn("Privacidade", text)
            self.assertEqual((out / "assets/a.js").read_text(), "console.log('ok')")
            self.assertNotIn("data-zentra-theme", (out / "other.html").read_text())
            self.assertTrue((out / "zentra/privacy.html").is_file())
            self.assertTrue((out / "SOURCE.txt").is_file())

    def test_reject_unsafe_paths_before_any_write(self):
        for name in ["../escape", "/absolute", "a/../escape", "a\\escape", "C:escape", "a//b", "./abc"]:
            with self.subTest(name=name), tempfile.TemporaryDirectory() as t:
                root = Path(t)
                archive = self.make_archive(root, [("safe.txt", "1"), (name, "2")])
                with self.assertRaises(ValueError):
                    p.extract_verified_archive(archive, root / "out")
                self.assertFalse((root / "out").exists())

    def test_reject_symlink(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            entry = zipfile.ZipInfo("link")
            entry.create_system = 3
            entry.external_attr = (stat.S_IFLNK | 0o777) << 16
            archive = self.make_archive(root, [(entry, "/etc/passwd")])
            with self.assertRaises(ValueError):
                p.extract_verified_archive(archive, root / "out")

    def test_reject_duplicate(self):
        with tempfile.TemporaryDirectory() as t, warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            root = Path(t)
            archive = self.make_archive(root, [("same", "a"), ("same", "b")])
            with self.assertRaises(ValueError):
                p.extract_verified_archive(archive, root / "out")

    def test_expansion_limit(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            archive = self.make_archive(root, [("a", "12345")])
            old = p.MAX_BYTES
            try:
                p.MAX_BYTES = 4
                with self.assertRaises(ValueError):
                    p.extract_verified_archive(archive, root / "out")
            finally:
                p.MAX_BYTES = old

    def test_preexisting_destination(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            archive = self.make_archive(root, [("a", "x")])
            output = root / "out"
            output.mkdir()
            with self.assertRaises(ValueError):
                p.extract_verified_archive(archive, output)

    def test_overlay_idempotent_and_scoped(self):
        decorated = p.decorate_document(HTML)
        self.assertEqual(decorated, p.decorate_document(decorated))
        other = "<html><head></head><body>unchanged</body></html>"
        self.assertEqual(p.decorate_document(other), other)


class ConfigTests(unittest.TestCase):
    def test_headers_preserved(self):
        config = json.loads((p.ROOT / "vercel.json").read_text())
        headers = {h["key"]: h["value"] for h in config["headers"][0]["headers"]}
        self.assertEqual(headers["Cross-Origin-Opener-Policy"], "same-origin")
        self.assertEqual(headers["Cross-Origin-Embedder-Policy"], "credentialless")
        self.assertEqual(headers["X-Content-Type-Options"], "nosniff")
        self.assertIn("frame-ancestors 'self'", headers["Content-Security-Policy"])
        self.assertEqual(headers["X-Robots-Tag"], "noindex, nofollow")
        self.assertTrue(headers["Strict-Transport-Security"].startswith("max-age="))

    def test_no_year_cache_for_stable_files(self):
        config = json.loads((p.ROOT / "vercel.json").read_text())
        for group in config["headers"]:
            for h in group["headers"]:
                if h["key"] == "Cache-Control":
                    self.assertNotIn("31536000", h["value"])


if __name__ == "__main__":
    unittest.main()
