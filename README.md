# beining-paper-reading

Beining Wu's paper-reading pipeline, packaged as a Claude skill. It
reads one paper into a verified notes file. The model extracts; the
human decides what things mean.

## Install

Copy this folder into your Claude Code skills directory:

- macOS / Linux: `~/.claude/skills/beining-paper-reading/`
- Windows: `%USERPROFILE%\.claude\skills\beining-paper-reading\`

## Run

In a Claude Code session:

    /beining-paper-reading 2606.05037

plus one sentence stating what your own work is about -- that sentence
is the lens, and extraction is filtered through it. Claude then follows
SKILL.md: fetch and convert (`scripts/fetch_paper.py`), extract, build
the notes file from `templates/notes_template.md`, and STOP at the
human gates.

Helper script requirements: Python 3, and either `pdftotext` (poppler)
or the `pypdf` package for the conversion.

## What comes out

One notes file per paper (see `examples/`, alongside the verification
logs): verbatim quotes with section numbers, a numbers table, candidate
passages under "touches my work" with no interpretations attached, and
a one-line receipt recording how deep the reading actually went and
what was verified.

Verification is mechanical (`scripts/verify_notes.py`: quotes verbatim
against the source text, numeric tokens present), and the two places
where a human has to stop are part of the pipeline, not an omission:
signing off on the verification log (step 4), and the judgment step
(step 5) -- connections and conclusions are never written by the model.
