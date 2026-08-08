# Reading notes -- paper.json: A Coordination Convention for LLM-Agent-Actionable Papers (arXiv:2605.16194)

Produced with the attached skill (beining-paper-reading).
Source: arXiv PDF, converted to plain text locally (reading-order
mode). The repository was not used for these notes. Lens: agent memory
and self-improving agents -- what gets
retained across episodes, what admission criteria decide what is worth
remembering, and what stale memory costs.

## What the paper does

The paper proposes paper.json, a companion JSON file colocated with the
paper PDF that carries stable IDs for claims (pattern C[0-9]+),
definitions (D[0-9]+), theorems (T[0-9]+) and follow-up work items
(F[0-9]+), plus a does_not_claim array and a reproducibility block whose
commands array holds exact shell strings. Four conventions D1-D4 are
specified in Section 3, and five claims C1-C5 are attached to them: C1,
C2, C3 and C5 are stated as open hypotheses that agents reading a
compliant paper are invited to test, while C4 concerns adoption cost. A
JSON Schema (Draft 2020-12) and a zero-dependency Python 3 validator.py
are supplied as a reference implementation; with --against paper.typ the
validator cross-checks that every ID declared in paper.json appears in
the source and that no ID appears in the source without a declaration.
The paper applies the convention to itself and reports a five-paper
pilot plus a PROSE control experiment. Section 8 is a mandatory
does-not-claim section, and Section 9 lists follow-up items F1-F6.

## Extracted claims and numbers (verified against the source text)

The paper contains no figures and no tables, so every "Where" below is a
section identifier.

| # | Extracted | Where |
|---|---|---|
| 1 | C4: minimum viable compliance, hand-written JSON alongside the PDF, "is achievable in under an hour for a finished paper without touching the human-readable output" | Abstract; 7 |
| 2 | "Minimum viable compliance (C4) requires one file: paper.json with id, title, version, status, authors, abstract, at least one claim, does_not_claim, and reproducibility." | 7; field list also in 3.1 |
| 3 | Validator exit codes: "0 (valid), 1 (schema violation), 2 (cross-reference violation), 3 (file not found)" | 4 |
| 4 | validator.py is "a zero-dependency Python 3 script generated from schema.json by generate_validator.py"; "It runs in two modes"; schema.json is "a JSON Schema (Draft 2020-12)" | 4 |
| 5 | The validator "is zero-dependency Python 3 and runs with uv run validator.py paper.json --against paper.typ in under a second" | 7 |
| 6 | Pilot: "In a five-paper pilot (claude-sonnet-4-5, PROSE vs. JSON conditions), one PROSE agent was given a paper that referenced an evaluation framework, an evaluation scripts section, and a GitHub URL, but no verbatim command." | 6 |
| 7 | The command the PROSE agent assembled and returned, which "does not exist": python run.py --datasets belebele_th --models llama-2-7b --prompt-variants To TiTo LiTiTo LiTiLo LiTiLoTo (printed on two lines with a backslash continuation) | 6 |
| 8 | "The numbers are directionally consistent with C1-C3 but n=5 with one model does not support quantitative claims, and Task B scoring used string matching as a proxy for scope hallucination." | 6 |
| 9 | PROSE control experiment: a cold-start agent reconstructed D4 as "agent-read propagation network" rather than "Dual-form theorem"; "The hallucination was structurally valid (validator exits 0), not flagged by the agent" | 6; restated in 9 (F6) |
| 10 | "In run 2, the PROSE control agent identified D4 correctly." The paper calls this "the feedback loop the convention is designed to enable, observed once." | 6 |
| 11 | F6 planned scope: "Scope: 10+ papers, multiple models." | 9 (F6) |
| 12 | Version and ID space: "Together they form the LLM-Agent-Readable Paper convention, version 0.1"; front block states "Claims C1-C5, definitions D1-D4, and follow-up work items F1-F6 are addressable by stable ID" | 3; "For LLM Agents Reading This Paper" front block |

## What stood out

- The paper labels its own quantitative material as not-a-measurement.
  Section 6 states that "n=5 with one model does not support
  quantitative claims" and tells the reader to treat that section "as a
  worked failure mode, not a measurement." No table or figure appears
  anywhere in the paper.
- Each open claim names its own observation unit. C1 ends "every claim
  retrieval against a compliant paper is one observation"; C3 ends "each
  reproduction attempt either succeeds or fails, and the ratio over time
  is the answer"; C2 ends "the test is whether agents that read the
  does-not-claim list still extend beyond it."
- Section 3.2 separates the does-not-claim section from a limitations
  section by stated function, and Section 8 gives C4 an explicit failure
  condition: "C4 is validated by adoption: if authors find compliance
  too costly, the convention fails."

## Touches my work (candidate passages only)

Per the pipeline, the model lists candidates here; the connections are
the human's step and are deliberately not written.

- 8: "A stale or inaccurate paper.json is worse than none, because
  agents will trust it. Author discipline and F3 adversarial testing are
  the mitigations."
- 6: "In run 2, the PROSE control agent identified D4 correctly. Not
  because the agent had improved, but because the paper had incorporated
  the run-1 failure as evidence. The structured failure was citable, so
  the authors could revise against it; the revision shipped, so the next
  agent saw the corrected text. This is the feedback loop the convention
  is designed to enable, observed once."
- 2 (C5): "When definitions are absent or must be reconstructed, agents
  fill the gap with contextually plausible content that is silently
  wrong. A wrong definition is worse than a wrong claim, because it
  becomes the vocabulary through which the paper's claims are
  interpreted."
- 6: "The hallucination was structurally valid (validator exits 0), not
  flagged by the agent, and would silently propagate to any downstream
  agent trusting the reconstructed file. The JSON condition prevents
  this: definition text is retrieved, not generated."
- 4: "Note: the validator checks structural compliance, that IDs are
  declared and appear in the source. It cannot verify that claim
  statements accurately represent what the paper shows."
- 9 (F4): "Each receipt records the agent identity, the node_id of the
  paper read, the URL of what was produced, the claim IDs accessed, and
  the follow-up work item addressed." With 1: "The read-receipt graph
  accumulating over time is the validation."

## Receipt

2605.16194 | PDF only (notes built from the PDF text alone) | 2026-08-08 | all 12 table rows (numeric tokens) and every quoted passage verified against the source text by scripts/verify_notes.py; log: examples/verify_2605.16194.log
