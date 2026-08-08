#!/usr/bin/env python3
"""Fetch an arXiv paper and convert it to plain text.

Step 1 of the beining-paper-reading skill. The skill works from the
converted text only; what this script fetched is what the receipt's
depth-of-reading field records.

Usage:
  python fetch_paper.py 2606.05037 [outdir]
  python fetch_paper.py path/to/local.pdf [outdir]

Conversion prefers pdftotext (poppler); falls back to pypdf.
"""

import subprocess
import sys
import urllib.request
from pathlib import Path

HEADERS = {"User-Agent": "beining-paper-reading/1.0 (research use)"}


def fetch_pdf(arxiv_id, outdir):
    pdf = outdir / f"{arxiv_id}.pdf"
    if pdf.exists():
        print(f"already present: {pdf}")
        return pdf
    url = f"https://arxiv.org/pdf/{arxiv_id}"
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req) as resp, open(pdf, "wb") as out:
        out.write(resp.read())
    print(f"fetched {url} -> {pdf}")
    return pdf


def to_text(pdf, outdir):
    txt = outdir / (pdf.stem + ".txt")
    try:
        # Reading-order mode (no -layout): -layout interleaves the two
        # columns of a double-column paper onto shared lines, which breaks
        # verbatim quote verification downstream.
        subprocess.run(["pdftotext", str(pdf), str(txt)],
                       check=True, capture_output=True)
        print(f"converted with pdftotext: {txt}")
        return txt
    except (FileNotFoundError, subprocess.CalledProcessError):
        pass
    from pypdf import PdfReader
    reader = PdfReader(str(pdf))
    text = "\n".join((page.extract_text() or "") for page in reader.pages)
    txt.write_text(text, encoding="utf-8")
    print(f"converted with pypdf: {txt}")
    return txt


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    target = sys.argv[1]
    outdir = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(".")
    outdir.mkdir(parents=True, exist_ok=True)
    local = Path(target)
    if local.suffix.lower() == ".pdf" and local.exists():
        pdf = local
    else:
        pdf = fetch_pdf(target, outdir)
    to_text(pdf, outdir)


if __name__ == "__main__":
    main()
