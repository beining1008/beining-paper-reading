# Reading notes -- Self-Reflective APIs (arXiv:2606.05037)

Produced with the attached skill (beining-paper-reading).
Source: arXiv PDF, converted to plain text locally (reading-order
mode). The repository was not used for these notes. Lens: agent memory
and self-improving agents -- what the
recovery feedback contains, what survives across episodes, and what
each retained piece would be worth.

## What the paper does

On validation failure, the API returns a machine-readable
recovery_feedback object whose suggestions[] array carries typed
actions with the literal fix parameters. Three conditions --
Traditional, Traditional Verbose, Reflective -- share identical
validation logic and identical task inputs; the only difference is
the shape of the failure response. A retry-loop agent (five retries
per task) merges suggestion parameters into its next request.

## Extracted claims and numbers (verified against the source text)

| # | Extracted | Where |
|---|---|---|
| 1 | Reflective lifts task completion +36.7pp over Verbose on claude-haiku-4-5 (96.7 vs 60.0, Fisher's exact p = 0.0011) and +40.0pp on claude-sonnet-4-6 (86.7 vs 46.7, p = 0.0022) | Tables 2, 4 |
| 2 | On gpt-4o-mini the Reflective-vs-Verbose gap is +13.3pp (63.3 vs 50.0), not significant (p = 0.435, OR 1.7) | Tables 2, 4 |
| 3 | Tokens per success: haiku 2,049 Reflective vs 3,597 Verbose, factor 1.76x [1.05, 3.09]; sonnet 2,504 vs 5,387, 2.15x [1.26, 3.99]; gpt-4o-mini 3,665 vs 3,548, 0.97x [0.47, 2.11] | Table 3 |
| 4 | Traditional tokens-per-success is divided by only 3-6 successes of 30; the authors call the column illustrative rather than precise | Table 3 caption, 5.3.2 |
| 5 | Mean retries: Traditional 4.0-4.6 (most exhaust the 5-retry budget), Verbose 2.6-2.8, Reflective 1.3-2.0 | 5.3.4 |
| 6 | Grid: 10 adversarial tasks x 3 modes x 3 runs x 3 models, N = 30 per (model, mode) cell | 5.3 |
| 7 | Reflective payload overhead is about 11% | 6.2.4 |
| 8 | Certified-brand task: Reflective 9/9 vs Verbose 1/9 (adv_ctx_001); cascade: 8/9 vs 3/9 (adv_cascade_001); triple constraint: 7/9 vs 0/9 (adv_combo_001) | 5.4.1, 6.1 |
| 9 | On adv_scale_001, Verbose 8/9 beats Reflective 6/9 -- where the diagnosis exposes enough to recompute, structure can trail prose | 6.1, 6.2.3 |
| 10 | Second domain (Acme billing, N = 30 per cell): Reflective 100.0 on every model, Verbose-vs-Reflective p = 3.64e-18; the authors say to read it as a portability check, not an effect size | 5.5.3 |
| 11 | The comparison holds only after auditing two classes of answer leakage (validator-message leaks, task-prompt leaks); audit_prompt_leakage.py shipped as CI | 5.2 |
| 12 | Statistics: Fisher's exact, two-sided, at the (model, mode) cell level; per-task slices have at most 9 attempts and carry no significance tests | 5.3.5, 5.5.4 |

## What stood out

- The audit comes before the headline. An earlier version had Verbose
  roughly tying Reflective; tracing that near-inversion is what
  exposed the two leakage classes, and the authors say so plainly.
- The null is load-bearing. The gpt-4o-mini cell is reported as the
  credibility anchor for the whole recipe domain.
- The Acme 100% arrives with its own warning attached: "exactly what
  a skeptical reader should expect when rule-authors and
  method-authors are the same people."

## Touches my work (candidate passages only)

Per the pipeline, the model lists candidates here; the connections
are the human's step and are deliberately not written.

- 5.5.4: "We do not measure latency, feedback-quality characteristics
  (actionability, completeness), or cross-episode learning."
- 5.5.2, single-agent-architecture threat: "More capable agents
  (ReAct with tool-use planning, multi-agent critics, agents with
  memory across episodes) might reason their way from the Verbose
  diagnosis to the literal fix the Reflective payload hands over
  directly."
- 5.2 and 6.1: the highest-lift fixes come from closed validator
  tables (CELIAC_SAFE_BRANDS, INCOMPATIBLE_COMBINATIONS); the
  scaling fixes are recomputable from the request.
- Deployment guidance: build reflective feedback for "real-time
  state dependencies (user profiles, quotas, session data)."
- Section 2: "Agent-side reflection still operates on whatever
  information the API chose to expose. Combining the two is open."

## Receipt

2606.05037 | PDF only (notes built from the PDF text alone) | 2026-08-08 | all 12 table rows (numeric tokens) and every quoted passage verified against the source text by scripts/verify_notes.py; log: examples/verify_2606.05037.log
