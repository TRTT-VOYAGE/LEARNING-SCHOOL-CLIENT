"""Tests for site-wide internal documentation link validation."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.validate_internal_links import extract_links, resolve, validate_docs


class InternalLinkValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.root = Path(self.temp.name) / "docs"
        (self.root / "sub").mkdir(parents=True)
        (self.root / "assets").mkdir()
        (self.root / "index.md").write_text("# Home\n", encoding="utf-8")
        (self.root / "target.md").write_text("# Target\n", encoding="utf-8")
        (self.root / "sub" / "page.md").write_text("# Page\n", encoding="utf-8")
        (self.root / "assets" / "image.png").write_bytes(b"image")

    def tearDown(self):
        self.temp.cleanup()

    def test_root_relative_html_route_maps_to_markdown_source(self):
        source = self.root / "index.md"
        target = resolve(source, "/target.html", self.root)
        self.assertEqual(target, self.root / "target.md")

    def test_relative_html_route_maps_from_current_page(self):
        source = self.root / "sub" / "page.md"
        target = resolve(source, "../target.html", self.root)
        self.assertEqual(target, self.root / "target.md")

    def test_root_relative_static_asset_resolves(self):
        target = resolve(self.root / "index.md", "/assets/image.png", self.root)
        self.assertTrue(target.is_file())

    def test_external_and_fragment_only_links_are_ignored(self):
        source = self.root / "index.md"
        self.assertIsNone(resolve(source, "https://example.com", self.root))
        self.assertIsNone(resolve(source, "#heading", self.root))
        self.assertIsNone(resolve(source, "mailto:hello@example.com", self.root))

    def test_markdown_links_are_extracted(self):
        links = extract_links("[Target](/target.html) ![Image](/assets/image.png)")
        self.assertEqual(links, ["/target.html", "/assets/image.png"])

    def test_liquid_relative_url_is_extracted(self):
        links = extract_links("[Home]({{ '/target.html' | relative_url }})")
        self.assertEqual(links, ["/target.html"])

    def test_links_inside_fenced_code_are_ignored(self):
        links = extract_links("Visible [link](/target.html)\n\n```md\n[example](/missing.html)\n```")
        self.assertEqual(links, ["/target.html"])

    def test_missing_local_link_fails_validation(self):
        (self.root / "index.md").write_text("[Missing](/missing.html)\n", encoding="utf-8")
        errors, pages, checked = validate_docs(self.root)
        self.assertEqual(pages, 3)
        self.assertEqual(checked, 1)
        self.assertEqual(len(errors), 1)
        self.assertIn("missing.html", errors[0])

    def test_all_valid_local_links_pass(self):
        (self.root / "index.md").write_text(
            "[Target](/target.html) [Image](/assets/image.png) [Nested](sub/page.html)\n",
            encoding="utf-8",
        )
        errors, pages, checked = validate_docs(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(pages, 3)
        self.assertEqual(checked, 3)


if __name__ == "__main__":
    unittest.main()
