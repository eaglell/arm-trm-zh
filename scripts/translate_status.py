#!/usr/bin/env python3
"""Generate and track the translation worklist.

Usage:
  translate_status.py <src_dir> <zh_dir>          # show progress
  translate_status.py <src_dir> <zh_dir> next N   # print next N files to translate
"""
import os
import sys
from pathlib import Path

src = Path(sys.argv[1])
zh = Path(sys.argv[2])


def all_src_files():
    for p in sorted(src.rglob("*.md")):
        if p.name.startswith("_"):
            continue
        yield p


def main():
    if len(sys.argv) > 3 and sys.argv[3] == "next":
        n = int(sys.argv[4]) if len(sys.argv) > 4 else 10
        count = 0
        for p in all_src_files():
            rel = p.relative_to(src)
            target = zh / rel
            if not target.exists():
                print(rel)
                count += 1
                if count >= n:
                    break
        return
    total = done = 0
    remaining_bytes = 0
    for p in all_src_files():
        total += 1
        rel = p.relative_to(src)
        if (zh / rel).exists():
            done += 1
        else:
            remaining_bytes += p.stat().st_size
    print(f"translated: {done}/{total} files ({100*done/max(total,1):.1f}%)")
    print(f"remaining:  {total-done} files, {remaining_bytes/1e6:.1f} MB of source text")


if __name__ == "__main__":
    main()
