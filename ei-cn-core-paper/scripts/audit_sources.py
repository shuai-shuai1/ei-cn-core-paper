#!/usr/bin/env python3
"""Deterministic source audit helper for EI/CN-core paper workflows.

Checks:
- PDF file header and EOF marker.
- Suspicious tiny PDFs and HTML masquerading as PDF.
- DOCX core properties.
- DOCX comments, revisions, custom properties, and hidden text hints.

This script does not verify whether a paper's content supports a citation.
"""
from __future__ import annotations

import argparse
import html
import os
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


PDF_HEAD_BYTES = 512
PDF_TAIL_BYTES = 4096
TINY_PDF_BYTES = 10_000


def read_head_tail(path: Path) -> tuple[bytes, bytes, int]:
    size = path.stat().st_size
    with path.open("rb") as file_obj:
        head = file_obj.read(PDF_HEAD_BYTES)
        if size <= PDF_TAIL_BYTES:
            file_obj.seek(0)
        else:
            file_obj.seek(max(size - PDF_TAIL_BYTES, 0))
        tail = file_obj.read()
    return head, tail, size


def check_pdf(path: Path) -> dict[str, object]:
    head, tail, size = read_head_tail(path)
    text_head = head.lower()
    return {
        "path": path,
        "size_bytes": size,
        "has_pdf_header": head.startswith(b"%PDF"),
        "has_eof_marker": b"%%EOF" in tail,
        "looks_like_html": b"<html" in text_head or b"<!doctype html" in text_head,
        "tiny_file": size < TINY_PDF_BYTES,
    }


def read_docx_xml(zipped_docx: zipfile.ZipFile, name: str) -> str | None:
    try:
        return zipped_docx.read(name).decode("utf-8", errors="replace")
    except KeyError:
        return None


def strip_xml_text(xml_text: str | None) -> str:
    if not xml_text:
        return ""
    try:
        root = ET.fromstring(xml_text)
        return " ".join(text.strip() for text in root.itertext() if text and text.strip())
    except ET.ParseError:
        return re.sub(r"<[^>]+>", " ", xml_text)


def docx_props(path: Path) -> dict[str, object]:
    result: dict[str, object] = {
        "path": path,
        "valid_zip": False,
        "creator": "",
        "last_modified_by": "",
        "created": "",
        "modified": "",
        "has_comments": False,
        "has_revisions_hint": False,
        "has_custom_props": False,
        "has_hidden_text_hint": False,
    }
    try:
        with zipfile.ZipFile(path) as zipped_docx:
            result["valid_zip"] = True
            names = set(zipped_docx.namelist())
            core = read_docx_xml(zipped_docx, "docProps/core.xml")
            if core:
                namespaces = {
                    "dc": "http://purl.org/dc/elements/1.1/",
                    "cp": "http://schemas.openxmlformats.org/package/2006/metadata/core-properties",
                    "dcterms": "http://purl.org/dc/terms/",
                }
                try:
                    root = ET.fromstring(core)

                    def find_text(xpath: str) -> str:
                        element = root.find(xpath, namespaces)
                        return element.text.strip() if element is not None and element.text else ""

                    result["creator"] = find_text("dc:creator")
                    result["last_modified_by"] = find_text("cp:lastModifiedBy")
                    result["created"] = find_text("dcterms:created")
                    result["modified"] = find_text("dcterms:modified")
                except ET.ParseError:
                    pass
            result["has_comments"] = any("comments" in name.lower() for name in names)
            result["has_custom_props"] = "docProps/custom.xml" in names
            document_xml = read_docx_xml(zipped_docx, "word/document.xml") or ""
            result["has_revisions_hint"] = any(
                tag in document_xml for tag in ["<w:ins", "<w:del", "<w:moveFrom", "<w:moveTo"]
            )
            result["has_hidden_text_hint"] = "w:vanish" in document_xml
    except zipfile.BadZipFile:
        pass
    return result


def md_bool(value: object) -> str:
    return "yes" if bool(value) else "no"


def md_escape(value: object) -> str:
    return html.escape(str(value), quote=False).replace("|", "\\|").replace("\n", " ")


def display_path(path: Path, root: Path) -> str:
    base = root if root.is_dir() else root.parent
    try:
        return os.path.relpath(path, base)
    except ValueError:
        return str(path)


def find_files(root: Path, suffix: str) -> list[Path]:
    if root.is_file():
        return [root] if root.suffix.lower() == suffix else []
    return sorted(path for path in root.rglob(f"*{suffix}") if path.is_file())


def write_report(root: Path, manuscript: Path | None, out: Path) -> None:
    if not root.exists():
        raise FileNotFoundError(f"Root path does not exist: {root}")
    if manuscript and not manuscript.exists():
        raise FileNotFoundError(f"Manuscript path does not exist: {manuscript}")

    pdfs = find_files(root, ".pdf")
    docxs = find_files(root, ".docx")
    if manuscript and manuscript.suffix.lower() == ".docx" and manuscript not in docxs:
        docxs.append(manuscript)

    lines = ["# Source Audit Report", "", f"Root: `{md_escape(root)}`", ""]

    lines += [
        "## PDF checks",
        "",
        "| File | Size | PDF header | EOF | HTML-like | Tiny |",
        "|---|---:|---|---|---|---|",
    ]
    for pdf_path in pdfs:
        result = check_pdf(pdf_path)
        lines.append(
            "| "
            + " | ".join(
                [
                    f"`{md_escape(display_path(pdf_path, root))}`",
                    str(result["size_bytes"]),
                    md_bool(result["has_pdf_header"]),
                    md_bool(result["has_eof_marker"]),
                    md_bool(result["looks_like_html"]),
                    md_bool(result["tiny_file"]),
                ]
            )
            + " |"
        )
    if not pdfs:
        lines.append("| _none_ |  |  |  |  |  |")

    lines += [
        "",
        "## DOCX checks",
        "",
        "| File | Valid zip | Creator | Last modified by | Created | Modified | Comments | Revisions hint | Custom props | Hidden text hint |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for docx_path in docxs:
        result = docx_props(docx_path)
        lines.append(
            "| "
            + " | ".join(
                [
                    f"`{md_escape(display_path(docx_path, root))}`",
                    md_bool(result["valid_zip"]),
                    md_escape(result["creator"]),
                    md_escape(result["last_modified_by"]),
                    md_escape(result["created"]),
                    md_escape(result["modified"]),
                    md_bool(result["has_comments"]),
                    md_bool(result["has_revisions_hint"]),
                    md_bool(result["has_custom_props"]),
                    md_bool(result["has_hidden_text_hint"]),
                ]
            )
            + " |"
        )
    if not docxs:
        lines.append("| _none_ |  |  |  |  |  |  |  |  |  |")

    lines += [
        "",
        "## Interpretation",
        "",
        "- `HTML-like=yes` or `PDF header=no` means the file is not a reliable PDF source.",
        "- `Comments=yes`, `Revisions hint=yes`, or populated `Creator` / `Last modified by` may be double-blind risks depending on journal rules.",
        "- This report is deterministic file QA only; content/citation matching still requires manual or model-assisted reading.",
    ]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Audit PDF validity and DOCX metadata for paper workflows.")
    parser.add_argument("--root", required=True, help="Project, manuscript, or reference directory")
    parser.add_argument("--manuscript", help="Optional manuscript DOCX path")
    parser.add_argument("--out", default="source_audit_report.md", help="Output markdown report")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    root = Path(args.root).expanduser().resolve()
    manuscript = Path(args.manuscript).expanduser().resolve() if args.manuscript else None
    out = Path(args.out).expanduser().resolve()
    write_report(root, manuscript, out)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
