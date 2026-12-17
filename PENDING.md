# Pending observations

One line per observation about a guideline that fell short in practice. Do not edit the guideline on the spot; log it here. The quarterly review (`REVIEW_PROCEDURE.md`) turns accumulated entries into proposed changes.

Log when: a reviewer finds a recurring flaw the guidelines should have prevented; a rule was skipped because it was impractical; something was improvised that a guideline should have covered; two documents contradict; an outside fact (model name, price, tool behaviour, reporting standard) has gone stale.

Entry format (append to **Open**, newest last):

    - YYYY-MM-DD | project | file (with version) | what happened | proposed fix (optional) | severity: low/med/high

A `high` entry (a rule that would produce wrong research results or unsafe actions) justifies an immediate version bump without waiting for the review.

## Open

- 2026-12-16 | comp_AI_benchmarking | algorithmic prompt v1_1 | the compsci area fits evaluation-methodology and judge-panel projects poorly (no human-rater section); psychology strategy §4 covers measurement validity | decide whether to add a pointer or a separate area; thin evidence from one project | severity: low
- 2026-12-16 | phil_CERT, all | model_compute_policy v1_2 §4 | the "local 4 GB GPU" figure and the new larger-GPU clause were written from the review's finding that 7B models ran on a larger card; the author has not confirmed the hardware | author to confirm hardware and the clause | severity: low
- 2026-12-16 | comp_psy_AI_psychology | psychology strategy v1_2 §9 | the rule that the author's ratings of AI outputs are researcher judgments, not participant data, is new and untested | author to confirm | severity: low

## Resolved

Addressed in the guideline revision of 2026-12-16 (math strategy and evaluation v1_12, math prompt v1_9, math file organization v1_4, compute policy v1_2, psychology strategy, prompt and evaluation v1_2, philosophy strategy, prompt, evaluation and file organization v1_4, compsci file organization v1_1, root `CLAUDE.md`, README, `check_guidelines.py`):

- Math prompt and file organization cited strategy v1.10; now v1.12, and `check_guidelines.py` guards version drift.
- Article-review order vs area audits: stated in the root `CLAUDE.md`, math §8.5/§8.6, psychology §10 and philosophy §8; a public repository now needs the stable review first.
- "Different family" relative to the drafter, and relabelling of earlier rounds: compute policy §2 and the area documents.
- Queue preconditions: compute policy §4. Handoff batching and the exception for OpenAI models as the object of study: policy §3.
- Pruning rule and top block for ROADMAP/STATUS: math v1_4, philosophy v1_4, compsci v1_1. Plan-in-other-files and README status block: math v1_4, philosophy v1_4.
- "Substantive change", outreach drafts held, transition for older Lean pilots: math strategy §8.5/§8.6.
- "Sol by default" removed from the math prompt; routing now follows the compute policy.
- Phrase-to-verdict mapping (psychology §5.3); three readiness notions related (psychology §10).
- "Leaving private status" includes sending a draft to one outside reader; metadata-only source status; pointer for computational studies in a philosophy project (philosophy v1_4).
- compsci file organization header said strategy v1.0 (v1_1).
