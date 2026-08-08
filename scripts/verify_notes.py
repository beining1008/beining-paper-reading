#!/usr/bin/env python3
"""Verify a notes file against the converted source text.

Step 4 of the beining-paper-reading skill. Two mechanical checks:

  1. every double-quoted passage in the notes must appear verbatim in
     the source text (after normalizing curly quotes, dashes, soft
     hyphens, and line-break whitespace);
  2. every numeric token in the notes' claims-and-numbers table must
     appear in the source text (comma variants tolerated).

The script prints a per-item log. The human reads the log and signs
the receipt; anything the script cannot find is either corrected from
the source or removed from the notes.

Usage:
  python verify_notes.py notes.md source.txt
"""

import re
import sys
from pathlib import Path


def normalize(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2013", "-").replace("\u2014", "-")
    s = s.replace("\u00ad", "")
    s = s.replace("\u00d7", "x")
    s = re.sub(r"-\s*\n\s*", "", s)
    s = re.sub(r"\s+", " ", s)
    return s


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    notes_path, source_path = Path(sys.argv[1]), Path(sys.argv[2])
    notes = notes_path.read_text(encoding="utf-8")
    source = normalize(source_path.read_text(encoding="utf-8", errors="replace"))
    source_nocomma = source.replace(",", "")

    failures = 0

    print(f"notes:  {notes_path.name}")
    print(f"source: {source_path.name}")
    print()
    print("-- quoted passages --")
    # Pair every quoted span (even short ones) so quote characters are
    # consumed in order, then verify only substantial passages.
    quotes = [q for q in re.findall(r'"([^"]+)"', notes)
              if len(q) >= 12 and "<" not in q and ">" not in q
              and not q.startswith(" |")]
    for q in quotes:
        ok = normalize(q) in source
        print(f"  [{'OK' if ok else 'MISSING'}] \"{q[:70]}\"")
        failures += 0 if ok else 1

    print()
    print("-- numbers table --")
    in_table = False
    for line in notes.splitlines():
        if line.startswith("| #"):
            in_table = True
            continue
        if in_table and not line.startswith("|"):
            in_table = False
        if not in_table or line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 2:
            continue
        row_id, claim = cells[0], cells[1]
        tokens = re.findall(r"\d[\d,]*(?:\.\d+)?(?:e-?\d+)?", claim)
        missing = []
        for t in tokens:
            variants = {t, t.replace(",", "")}
            if not any(v in source or v in source_nocomma for v in variants):
                missing.append(t)
        if missing:
            failures += 1
            print(f"  [CHECK ROW {row_id}] tokens not found in source: {missing}")
        else:
            print(f"  [OK row {row_id}] {len(tokens)} numeric tokens found")

    print()
    if failures:
        print(f"RESULT: {failures} item(s) need human attention.")
        sys.exit(1)
    print("RESULT: all quoted passages and numeric tokens located in source.")


if __name__ == "__main__":
    main()
