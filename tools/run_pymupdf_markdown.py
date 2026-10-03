#!/usr/bin/env python3
"""Run a local PyMuPDF/pymupdf4llm PDF-to-Markdown conversion (no network, no GPU).

Contract mirrors tools/run_mineru_production.py: single read-only source PDF in,
one new output directory out (refuses to overwrite), SHA-256 provenance, a
production-status.json, and a non-zero exit code unless the conversion is clean.

Output layout:
  <output>/input/input.pdf            working copy (SHA-256 verified against source)
  <output>/markdown.md                assembled fulltext, per-page `<!-- page N -->` markers
  <output>/images/                    extracted figures (relative refs from markdown.md)
  <output>/production-status.json     status, provenance, page count, warnings

Page mapping is exact (page_chunks mode): `page_mapping: direct`. A detected
machine-translated source PDF (e.g. GPT-Academic banner) sets `source_warning`;
the caller must treat such a PDF as unfit for the original-text evidence layer.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

TRANSLATED_PDF_MARKERS = (
    "GPT-Academic",
    "gpt_academic",
    "翻译内容可靠性无保障",
    "当前大语言模型",
)

IMAGE_REF = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def timestamp() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--input", type=Path, required=True, help="source PDF (read only)")
    parser.add_argument("--output", type=Path, help="new output/run directory; must not exist")
    parser.add_argument("--no-images", action="store_true", help="skip figure extraction (text only)")
    args = parser.parse_args()

    source = args.input.expanduser().resolve()
    if not source.is_file() or source.suffix.lower() != ".pdf":
        parser.error(f"input must be an existing PDF: {source}")
    output = (args.output.expanduser().resolve() if args.output else None)
    if output is None:
        parser.error("pass --output <new directory> (no configured archive_root for this runner)")
    if output.exists():
        parser.error(f"output already exists; refusing to overwrite: {output}")

    try:
        import pymupdf
        import pymupdf4llm
    except ImportError:
        print("FAIL: pymupdf4llm not installed; run: python -m pip install pymupdf4llm", file=sys.stderr)
        return 2

    output.mkdir(parents=True)
    input_dir, images_dir = output / "input", output / "images"
    input_dir.mkdir()
    work_pdf = input_dir / "input.pdf"
    shutil.copyfile(source, work_pdf)
    source_hash, working_hash = digest(source), digest(work_pdf)
    if source_hash != working_hash:
        parser.error("read-only source and working copy SHA-256 differ")

    with pymupdf.open(work_pdf) as doc:
        page_count = doc.page_count
        first_page_text = doc[0].get_text("text") if page_count else ""
    source_warning = next((m for m in TRANSLATED_PDF_MARKERS if m in first_page_text), None)

    # pymupdf4llm writes image refs as "<image_path>/<name>"; chdir so a relative
    # "images" path lands inside the output directory and refs stay relative.
    previous_cwd = Path.cwd()
    os.chdir(output)
    try:
        chunks = pymupdf4llm.to_markdown(
            str(work_pdf),
            write_images=not args.no_images,
            image_path="images",
            page_chunks=True,
        )
    finally:
        os.chdir(previous_cwd)

    pages: list[str] = []
    for index, chunk in enumerate(chunks, start=1):
        number = chunk.get("metadata", {}).get("page_number") or index
        pages.append(f"<!-- page {number} -->\n{chunk.get('text', '').strip()}\n")
    markdown = "\n".join(pages)

    missing_images: list[str] = []
    if not args.no_images:
        for _, ref in IMAGE_REF.findall(markdown):
            if not (output / ref.replace("/", os.sep)).is_file():
                missing_images.append(ref)

    (output / "markdown.md").write_text(markdown, encoding="utf-8")
    image_files = len(list(images_dir.glob("*"))) if images_dir.is_dir() else 0
    text_ok = page_count == len(chunks) and len(markdown.strip()) > 0
    status = {
        "converter": f"pymupdf4llm {getattr(pymupdf4llm, '__version__', '?')} / pymupdf {pymupdf.__version__ if hasattr(pymupdf, '__version__') else pymupdf.VersionBind}",
        "started_at": timestamp(),
        "source_pdf": str(source),
        "working_pdf": str(work_pdf),
        "source_read_only": True,
        "sha256": source_hash,
        "pages": page_count,
        "chunks": len(chunks),
        "images": image_files,
        "missing_images": missing_images,
        "source_warning": (
            f"machine-translated PDF detected (marker: {source_warning}); "
            "unfit as original-text evidence — fetch the original-language PDF into Zotero first"
        ) if source_warning else None,
        "page_mapping": "direct",
        "returncode": 0,
        "final_status": "PYMUPDF_COMPLETED_CLEAN" if text_ok and not missing_images else "PYMUPDF_FAILED",
    }
    (output / "production-status.json").write_text(
        json.dumps(status, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({
        "output": str(output),
        "status": status["final_status"],
        "pages": page_count,
        "images": image_files,
        "missing_images": len(missing_images),
        "source_warning": bool(source_warning),
    }, ensure_ascii=False))
    if source_warning:
        print(f"WARN: {status['source_warning']}", file=sys.stderr)
    return 0 if status["final_status"] == "PYMUPDF_COMPLETED_CLEAN" else 2


if __name__ == "__main__":
    raise SystemExit(main())
