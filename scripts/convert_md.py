#!/usr/bin/env python3
"""Convert fetched topic HTML (content.jsonl) into per-chapter Markdown files.

Usage: convert_md.py <content.jsonl> <src_dir>

- One .md per topic, organized by slug path components.
- Uses pandoc for HTML -> GFM conversion.
- Emits _tree.json capturing slug/label/depth for downstream tooling.
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

JSONL = sys.argv[1]
SRC = Path(sys.argv[2])

TOP = "Arm® Architecture Reference Manual for A-profile architecture"
TITLES = {
    "Part A": "Part A 架构简介与概述",
}


def slug_parts(slug: str):
    return [p for p in slug.split("/") if p]


def main():
    SRC.mkdir(parents=True, exist_ok=True)
    n = ok = 0
    tree = {}
    with open(JSONL) as f:
        for line in f:
            try:
                rec = json.loads(line)
            except Exception:
                continue
            n += 1
            slug = rec.get("slug", "")
            html = rec.get("html", "")
            label = rec.get("label", "")
            if not slug:
                continue
            parts = slug_parts(slug)
            depth = len(parts)
            if not html:
                # Container node: still record in tree.
                tree[slug] = {"label": label, "depth": depth, "file": None}
                continue
            outdir = SRC.joinpath(*parts[:-1]) if len(parts) > 1 else SRC
            outdir.mkdir(parents=True, exist_ok=True)
            base = parts[-1]
            outfile = outdir / f"{base}.md"
            with tempfile.NamedTemporaryFile(suffix=".html", delete=False, dir="/tmp") as tf:
                tf.write(html.encode("utf-8"))
                tmp = tf.name
            try:
                md = subprocess.run(
                    ["pandoc", "-f", "html", "-t", "gfm", "--wrap=none", tmp],
                    capture_output=True, text=True, check=True,
                ).stdout
            except subprocess.CalledProcessError:
                md = html  # fallback: raw html
            finally:
                os.unlink(tmp)
            heading = "#" * min(depth + 1, 6)
            with open(outfile, "w", encoding="utf-8") as o:
                o.write(f"{heading} {label or base}\n\n")
                o.write(md.strip() + "\n")
            ok += 1
            tree[slug] = {"label": label, "depth": depth, "file": str(outfile.relative_to(SRC))}
    with open(SRC / "_tree.json", "w", encoding="utf-8") as f:
        json.dump(tree, f, ensure_ascii=False, indent=1)
    print(f"processed {n} records, wrote {ok} markdown files -> {SRC}")


if __name__ == "__main__":
    main()
