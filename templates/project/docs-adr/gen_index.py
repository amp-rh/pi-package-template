#!/usr/bin/env python3
"""ADR index generator: the single authority for docs/adr/INDEX.md.

Regenerates INDEX.md from the ADR dirents (rule 9: generated-and-gated, never
hand-maintained). `--check` exits 1 with a diff hint when the committed index
is stale. `pi-harness check` runs this in --check mode (group: adr).

Usage:
    python3 docs/adr/gen_index.py [--adr-dir DIR] [--check]
"""

import argparse
import re
import sys
from pathlib import Path

BANNER = "# ADR index (generated, do not edit; run docs/adr/gen_index.py)"


def parse_adr(path: Path):
    text = path.read_text(encoding="utf-8", errors="ignore")
    status = "unknown"
    m = re.search(r"^status:\s*(\S+)", text, re.MULTILINE)
    if m:
        status = m.group(1)
    title = path.stem
    m = re.search(r"^#\s+\d*\s*\.?\s*(.+)$", text, re.MULTILINE)
    if m:
        title = m.group(1).strip()
    num = re.match(r"(\d+)", path.stem)
    return int(num.group(1)) if num else 9999, title, status


def render(adr_dir: Path) -> str:
    rows = []
    for path in sorted(adr_dir.glob("*.md")):
        if path.name == "INDEX.md":
            continue
        num, title, status = parse_adr(path)
        rows.append((num, f"| {num:04d} | [{title}]({path.name}) | {status} |"))
    lines = [
        BANNER,
        "",
        "| # | Decision | Status |",
        "|---|---|---|",
    ]
    lines.extend(row for _, row in sorted(rows))
    lines.append("")
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--adr-dir", type=Path, default=Path(__file__).resolve().parent)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)

    index = args.adr_dir / "INDEX.md"
    rendered = render(args.adr_dir)
    if args.check:
        current = index.read_text(encoding="utf-8") if index.exists() else ""
        if current != rendered:
            print(f"stale: {index} does not match regeneration; run "
                  f"python3 {Path(__file__).name} and commit", file=sys.stderr)
            return 1
        return 0
    index.write_text(rendered, encoding="utf-8")
    print(f"wrote {index} ({len(rendered)}B)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
