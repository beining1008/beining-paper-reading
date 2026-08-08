---
name: beining-paper-reading
description: Beining Wu's paper-reading pipeline. Use when asked to read a research paper through this pipeline. It produces a per-paper notes file of verbatim quotes and hand-checked numbers, with explicit human verification gates. The model extracts; the human decides what things mean.
---

# Beining's paper-reading pipeline

The full loop has two stages: reading, then drafting. This skill covers
reading -- from a paper to a verified notes file. The division of labor
is fixed throughout: the model writes the words, the human decides the
content.

## Inputs

- An arXiv ID, or a local PDF.
- One sentence from the human stating what their own work is about.
  This is the lens; extraction is filtered through it.

## Steps

**1. Acquire.**
Download the PDF from arXiv and convert it to plain text locally
(`scripts/fetch_paper.py` does both; it takes an arXiv ID or a local
PDF path). Work only from that text. Do not use abstracts, reviews, or
third-party summaries as sources. Do not fetch the paper's repository
or supplementary material unless the human asks for it. Record what
was actually accessed -- this becomes the depth-of-reading field in
the output.

**2. Extract.**
From the plain text, pull out:

- the main claims, as close to verbatim as possible, each with its
  section number;
- the headline numbers, and the tables or figures they come from;
- any explicit does-not-claim or limitations statements;
- every passage that touches the human's stated lens.

**3. Build the notes file.**
One file per paper, named `notes_<id>_<slug>.md`, starting from
`templates/notes_template.md`, with this fixed structure:

- header: paper ID and version, date read, depth of reading;
- verbatim quotes, each with its section number;
- a numbers table: every number cited in the notes, and where it
  appears in the PDF;
- a "touches my work" section: the model may list candidate passages,
  but writes no connections. Connections belong to the human.

**4. Verification gate.**
STOP. Run `scripts/verify_notes.py <notes.md> <source.txt>`:

- every double-quoted passage in the notes must be found verbatim in
  the converted source text;
- every numeric token in the claims-and-numbers table must be present
  in the source.

The human reads the log and signs off. Anything the script cannot find
is corrected from the source or removed -- it does not stay in the
notes on trust. The receipt records what was verified and how.

**5. Judgment -- human only.**
The connections to the human's own work, and any questions that go into
correspondence, are written by the human from the verified notes. The
model does not draft these.

## Rules

1. Every statement in the notes must trace to a passage the human can
   point to in the PDF. If it cannot be traced, it does not go in.
   The check, per statement: (a) it carries a section or table number;
   (b) if quoted, the exact wording can be found in the PDF by text
   search -- paraphrase is never presented as quotation; (c) numbers
   match the cited table in value, unit, and what is being counted;
   (d) nothing beyond what the paper says -- interpretations and
   implications are the human's, and are not written by the model.
2. State the depth of reading honestly (PDF only / PDF + JSON /
   PDF + repository). The notes must never imply a deeper read than
   happened.
3. Facts must not change between what the source says and what the
   notes say. English is the human's second language; the model's job
   is prose, never content.

## Output

The notes file, plus a one-line reading receipt:

`<paper ID> | <depth of reading> | <date> | <what was verified, and how>`

## Package layout

- `scripts/fetch_paper.py` -- step 1 helper (arXiv ID or local PDF, to plain text).
- `scripts/verify_notes.py` -- step 4 checker (quotes verbatim, numbers present).
- `templates/notes_template.md` -- the fixed structure for step 3.
- `examples/` -- real runs of this skill, verification logs included.

## Out of scope

The drafting stage -- the human states the points to make; the model
improves wording and structure with facts frozen; final edits by hand;
the sent version is the human's -- is part of the full loop but not of
this skill, and is not exercised in cross-runs.
