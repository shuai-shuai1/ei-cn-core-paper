import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ei-cn-core-paper" / "scripts"))

import audit_sources  # noqa: E402


def write_minimal_docx(path: Path) -> None:
    core_xml = """<?xml version="1.0" encoding="UTF-8"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
 xmlns:dc="http://purl.org/dc/elements/1.1/"
 xmlns:dcterms="http://purl.org/dc/terms/">
 <dc:creator>Alice</dc:creator>
 <cp:lastModifiedBy>Bob</cp:lastModifiedBy>
 <dcterms:created>2026-01-01T00:00:00Z</dcterms:created>
 <dcterms:modified>2026-01-02T00:00:00Z</dcterms:modified>
</cp:coreProperties>"""
    document_xml = """<?xml version="1.0" encoding="UTF-8"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
 <w:body><w:p><w:ins><w:r><w:t>changed</w:t></w:r></w:ins></w:p></w:body>
</w:document>"""
    comments_xml = """<?xml version="1.0" encoding="UTF-8"?>
<w:comments xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" />"""
    with zipfile.ZipFile(path, "w") as docx:
        docx.writestr("docProps/core.xml", core_xml)
        docx.writestr("docProps/custom.xml", "<Properties />")
        docx.writestr("word/document.xml", document_xml)
        docx.writestr("word/comments.xml", comments_xml)


class AuditSourcesTest(unittest.TestCase):
    def test_check_pdf_flags_pdf_and_html(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            valid_pdf = root / "valid.pdf"
            valid_pdf.write_bytes(b"%PDF-1.7\nbody\n%%EOF\n")

            html_pdf = root / "login.pdf"
            html_pdf.write_bytes(b"<!doctype html><html>login</html>")

            valid = audit_sources.check_pdf(valid_pdf)
            html = audit_sources.check_pdf(html_pdf)

        self.assertIs(valid["has_pdf_header"], True)
        self.assertIs(valid["has_eof_marker"], True)
        self.assertIs(html["has_pdf_header"], False)
        self.assertIs(html["looks_like_html"], True)

    def test_docx_props_detects_metadata_and_revision_hints(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            docx_path = Path(tmp_dir) / "paper.docx"
            write_minimal_docx(docx_path)

            props = audit_sources.docx_props(docx_path)

        self.assertIs(props["valid_zip"], True)
        self.assertEqual(props["creator"], "Alice")
        self.assertEqual(props["last_modified_by"], "Bob")
        self.assertIs(props["has_comments"], True)
        self.assertIs(props["has_revisions_hint"], True)
        self.assertIs(props["has_custom_props"], True)

    def test_write_report_uses_relative_paths(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            (root / "refs").mkdir()
            pdf_path = root / "refs" / "paper.pdf"
            pdf_path.write_bytes(b"%PDF-1.4\n%%EOF\n")
            docx_path = root / "paper.docx"
            write_minimal_docx(docx_path)
            out_path = root / "report.md"

            audit_sources.write_report(root, docx_path, out_path)
            report = out_path.read_text(encoding="utf-8")

            self.assertIn("`refs", report)
            self.assertIn("paper.docx", report)
            self.assertNotIn(str(root / "refs" / "paper.pdf"), report)


if __name__ == "__main__":
    unittest.main()
