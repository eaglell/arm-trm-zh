#!/usr/bin/env python3
"""Extract ARM documentation PDF into per-chapter Markdown files.

Usage: extract_pdf.py <pdf> <src_dir>

- Uses the embedded PDF bookmark tree (TOC) to split into Parts/Chapters.
- Strips repeated headers/footers on every page.
- Emits one .md file per chapter, preserving heading levels.
"""
import re
import sys
import unicodedata
from pathlib import Path

import pymupdf

# ARM letter pages: 612x792 pt; running header above y=60, footer below y=720.
HEADER_Y_MAX = 60.0
FOOTER_Y_MIN = 720.0


def clean_block(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    return "\n".join(lines)


def slugify(title: str) -> str:
    t = title.strip()
    t = re.sub(r"[^\w\s-]", "", t, flags=re.UNICODE)
    t = re.sub(r"[\s_]+", "-", t)
    return t.lower()[:80].strip("-")


def main(pdf_path: str, src_dir: str):
    doc = pymupdf.open(pdf_path)
    toc = doc.get_toc()
    if not toc:
        sys.exit("PDF has no bookmark TOC; cannot split chapters")

    out = Path(src_dir)
    out.mkdir(parents=True, exist_ok=True)

    # Build chapter list: (level, title, page1-based, end-page1-based)
    entries = []
    for i, (lvl, title, pg) in enumerate(toc):
        start0 = pg - 1
        end0 = (toc[i + 1][2] - 1) if i + 1 < len(toc) else doc.page_count
        entries.append((lvl, title, start0, min(end0, doc.page_count)))

    manifest = []
    part_dir = out
    part_name = ""
    for lvl, title, start0, end0 in entries:
        if lvl == 1:
            # Top level: Part (or front-matter like Contents)
            part_name = slugify(title)
            part_dir = out / f"{part_name}"
            part_dir.mkdir(exist_ok=True)
        safe = slugify(title)
        fname = part_dir / f"{safe}.md"
        with open(fname, "w", encoding="utf-8") as f:
            f.write(f"# {title}\n\n")
            for pno in range(start0, end0):
                page = doc[pno]
                for b in page.get_text("blocks"):
                    if b[6] != 0:  # skip image blocks
                        continue
                    y0, y1 = b[1], b[3]
                    if y1 < HEADER_Y_MAX or y0 > FOOTER_Y_MIN:
                        continue  # running header / footer
                    txt = clean_block(b[4])
                    if txt:
                        f.write(txt + "\n\n")
        manifest.append((lvl, title, fname.name, str(fname.relative_to(out)), end0 - start0))

    with open(out / "_manifest.md", "w", encoding="utf-8") as f:
        f.write("# Extraction manifest\n\n")
        f.write("| level | title | file | pages |\n|---|---|---|---|\n")
        for lvl, title, _, rel, npages in manifest:
            f.write(f"| {lvl} | {title} | {rel} | {npages} |\n")
    print(f"Extracted {len(manifest)} sections from {doc.page_count} pages -> {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
