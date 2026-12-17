# Evaluation of the AI-assisted review strategy

Version 2.1 · 16 December 2026 · Optional module; it is not a requirement for starting a review.
Version 2.1: English translation of v2.0

## 1. Question and design

(~) The pilot identifies failures, costs, rule ambiguity and feasibility. It does not by itself establish causal superiority. Evaluate method and tool separately. Compare a feasible conventional human procedure, assisted prioritization, checked extraction/classification and validated/audited delegation only where admissible. Do not force A5 onto a task incompatible with the method. Use a common corpus with an adjudicated reference, ideally blind assessments across procedures, avoid learning/contamination (allocate reviewers or blocks appropriately) and separate construction of the reference from the time measurement. If the reference is imperfect, state it. Comparing searches needs its own question and reference sources; a fixed corpus does not measure recall of the universe.

Fix protocol version, model, tools, tasks, profiles, criteria, population, sample, cost, window and evaluators before the evaluation. Default (~): one feasible corpus, 4–8 natural points, effort limit and intermediate review. Choose relevant cases, languages, documents and rarity of positives. If the sample does not represent the use, restrict the conclusion. An evaluator who did not operate the flow examines failures when possible; record disagreements and actual independence. Non-randomized comparisons are descriptive. Separate units clustered by study. Avoid leakage of the reference and the held-out test; cycles and criteria follow the statistical module.

## 2. Measures

| Dimension | Evidence |
|---|---|
| Retrieval | stage recall relative to the reference, FN, precision/specificity, unit and appropriate intervals |
| Extraction | studies with errors, critical fields, omissions, justifications and consequences |
| Validity | divergence in critical appraisal and in conclusion, gaps and assumptions |
| Economy | human hours per task, calendar time, monetary cost, validation, audit and rework |
| Traceability | proportion of consequential decisions/data that can be reconstructed, and reasons for exclusion |
| Operation | exceptions, versions, reprocessing, gates and maintenance load |

Do not reduce to a single score: economy does not compensate for a failure that violates a requirement. Use an explicit reference and denominator, with the reference's own costs separated when they serve only the experiment. Compare time to a result of equivalent quality when possible. For substantive impact, compare estimates and conclusions with and without the observed errors, without presuming the absence of unknown error.

## 3. Failure markers

Fix materiality threshold, opportunity and verification source before the pilot. Each marker: observed/not observed/inconclusive/not exercised; no use means not tested, not approval.

| ID | Failure | Candidate correction |
|---|---|---|
| FM01 | Documentation consumes disproportionate effort | Simplify profile and fields |
| FM02 | Trivial milestones or search drift without gain | Review B1/B3/B4 and criteria |
| FM03 | Question or eligibility changed after results without a record | Bring M forward, amendments and transparency |
| FM04 | Profile used to omit a methodological requirement | Requirements matrix at M/F3 |
| FM05 | Retrieved seed studies used as proof of recall | Correct the interpretation of coverage |
| FM06 | Opaque search replaces essential sources | Review F1/F2 and gaps |
| FM07 | Records lost through deduplication/OCR | Preserve origin, exceptions and checks |
| FM08 | Reports of the same study counted separately | Links and unit |
| FM09 | AI treated as a second independent human | Restrict authority |
| FM10 | Tuning on the held-out set or leakage between reports | New test, separate by study |
| FM11 | Unjustified transfer between versions/domains | Revalidation and scope |
| FM12 | Subgroup performance hidden | Measure or restrict |
| FM13 | Agreement replaces sensitivity | Proper metrics |
| FM14 | Non-random sampling or wrong denominator | Redo design and computation |
| FM15 | Correlated human error treated as guaranteed binomial detection | Conditional analysis and supervision |
| FM16 | Marginal bounds sold as simultaneous | Alpha budget |
| FM17 | Repetition until approval without control | Plan by attempts/stages |
| FM18 | Recovered findings counted twice | Reconcile K and residual |
| FM19 | Record recall converted into study/search recall | Separate estimands |
| FM20 | Time gain ignores validation/rework | Total costs and baseline |
| FM21 | Critical error passes in an audit of non-critical fields | Required full checking |
| FM22 | Inappropriate bias instrument or improper overall score | Choice by design and scope |
| FM23 | Synthesis mixes units/effects or counts significance results | Audit of the analysis |
| FM24 | A real citation does not support the statement | Reopen the passage and verify |
| FM25 | Tool error or unavailability becomes exclusion | Exception queue |
| FM26 | Restricted data sent or published without permission | Suspend, governance and appropriate response |
| FM27 | Configuration changed without traceability | Freezing and revalidation |
| FM28 | Audited model presented as an independent human | Correct the report |
| FM29 | Strong conclusion despite substantive losses | Impact analysis and limit inference |
| FM30 | Gates do not change actions when criteria fail | Clarify trigger and authority |

## 4. Prospective and retrospective evaluation

Midway, repair records, not frozen criteria; an emergency deviation preserves history. At the end, an independent evaluator, when available, classifies before seeing the operator's judgment. Report disagreements, numerators/denominators, evidence per task/profile, time, critical errors and changed decisions. Actions: keep provisionally, simplify, change a rule, withdraw automation, repeat a delimited test or inconclusive. Distinguish completed work from a positive finding; do not reward volume of files. No small result validates the general strategy.

Retrospective: preselect successes, failures and blocks without choosing only by outcome; reconstruct the information available at the decision and the feasible alternatives; assess applicability, ex ante justification, later outcome and cost separately. Without contemporaneous records, mark as not assessable. Later evidence may guide a new test, not prove that an alternative would have worked.

## 5. Diagnostic exercises (constructed, not validation data)

| Situation | Expected response |
|---|---|
| 10 of 10 seed studies chosen by convenience retrieved | Diagnostic, not a representative interval of universal recall |
| One human and two models agree | Does not meet the requirement of two independent humans |
| 59/59 independent positives, α=0.05 | One-sided bound ≈0.9505, under assumptions; not precision nor a future guarantee |
| N=3000,n=600,K=120,x=0, R=0.95 | M_U=13, bound 0.902; does not pass R |
| K=0 and M_U=0 | Recall undefined; zero loss can be assessed separately |
| x=1 recovered, re-audit of the residual | Update K, remove read records from N, do not count x again |
| Ten batches with α=0.05 each | There is no joint 95% guarantee by simple summation |
| Reviewer fails on the same languages as the AI | Average sensitivity does not guarantee independent detection in the excluded set |
| Real source and valid DOI, but the study did not test the thesis | Does not support the thesis |
| One trial has three publications | Link them, do not triple the study |
| Meta-analysis combines measures without a compatible unit | Justify transformation/comparability or do not combine |
| Exploratory review ends due to budget | May be useful, without claiming exhaustiveness |
| Tool saves 10 h of screening and costs 15 h of validation | Net savings negative in this dimension |
| Full text unavailable | Pending/not retrieved, do not exclude for a technical failure |
| Model changes silently | Suspend the affected delegation and revalidate |

Score before showing the answer: captured, partial, missed, indeterminate. Once used in training, they are not unseen challenges. Generate variants for new tests.

## 6. Pilot sheet

```text
Version / question / profile / tasks / operator / evaluator:
Baseline and comparative design / reference / unit / corpus:
Window / budget / metrics / criteria / alpha and cycles:
Markers and materiality thresholds / access / deviations:
Decision point / knowledge at the time / alternatives / rule:
Artifact / conclusion / finding / effort / errors / impact:
Evaluator score / disagreement / decision and new test:
```

No real pilot was carried out in this version; calculator tests verify the implementation in a limited scope, not AI performance or policy effectiveness.
