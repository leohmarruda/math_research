# Literature review project organization

Version 2.1 · 16 December 2026 · Modular convention for the E/I/G profiles.
Version 2.1: English translation of v2.0

## 1. Minimum structure and extensions

```text
project/
  README.md                  # question, modality, profile, reading and reproduction
  STATUS.md                  # current state, limits and gate decisions
  ROADMAP.md                 # next increments, budget and triggers
  HANDOFF.md                 # handover when needed
  protocol/                  # protocol, validation plan, manual, amendments
  search/                    # strings, log, seed studies and permitted exports
  records/                   # IDs, deduplication, screening, links, open items
  evidence/                  # record sheets, permitted excerpts, extraction, critical appraisal
  analysis/                  # scripts, models, dependencies, results
  audit/                     # held-out test, sampling plan, batches, decisions
  manuscripts/               # current source per product
  references/                # bibliography and access ledger
  reports/                   # quality, sensitivity, updates, method evaluation
  deliverables/              # frozen snapshots
  archive/                   # superseded and history
```

In E, a question sheet, source ledger, notes and report may suffice. Do not create empty directories. Licensed or sensitive files are kept in separate authorized storage, with a non-revealing pointer; do not copy texts or personal data for convenience. Catalogs and strategy are reusable governing documents, not project evidence.

## 2. One authority per record

| Record | Suggested location | Minimum content |
|---|---|---|
| Scientific protocol | `protocol/protocol.md` | version, date, question, unit, criteria, sources, methods, synthesis, M decisions |
| Validation plan | `protocol/validation.md` | task, configuration, sets, reference, metrics, thresholds, alpha, cycles |
| Frozen manual | `protocol/manual.md` | prompts, tools, exceptions and A decision |
| Amendments | `protocol/amendments.md` | previous/new, reason, date, exposure to data, impact |
| Search log | `search/log.csv` | search_id, interface, string/file, filters, date/time, count, export, person responsible |
| Records | `records/records.csv` | record_id, search_id, metadata, duplicate_of, report_id, state |
| Screening | `records/decisions.csv` | ID, stage, batch, version, reviewer/type, decision, reason, date, adjudication |
| Links | `records/links.csv` | report_id, study_id, source of the link, confidence, open item |
| Extraction | `evidence/extraction.csv` | study_id, report_id, field, original value, locator, derived value, verifier |
| Risk of bias | `evidence/appraisal.csv` | study/outcome_id, instrument/version, domain, judgment, justification, locator, review |
| Audit | `audit/batches.csv` | stage/unit, batch, configuration, N,n,x,K, alpha, s, M_U, rule, recovered findings, decision |
| Source/claim | `references/sources.md` | source_id, version, access, locator, claim_id, support, limitations |
| Synthesis | `analysis/README.md` | data/versions, commands, environment, parameters and results |
| Cumulative record | `reports/decisions.md` | gate, evidence, person responsible, date, cause, affected batches, next action |

The protocol governs prospective decisions; the manual governs execution; raw data govern what was observed; adjudication governs current decisions; the executed analysis governs numbers; the manuscript governs prose. Divergences are reconciled, not resolved by choosing the most convenient version. Stable IDs and many-to-many relations when necessary; do not confuse bibliographic deduplication with grouping of studies. Preserve adjudication versions.

## 3. Reproducibility and protection

Record available model version, provider, date, parameters, prompt, combination policy, parser/OCR, code, input and output, failures, cost, license and retention. If a remote model cannot be pinned, declare it; keep permitted outputs and reference cases. Separate the held-out test from development by access and IDs; block use of held-out labels in tuning. Keep the frozen list of exclusions, sampling method, algorithm, random seed and sampled IDs; the random seed alone does not guarantee re-execution if the order/list changes. Do not let the AI choose the sample by convenience.

Immutable raw data, transformation by scripts and recorded environment. Unreported/missing/ambiguous data have distinct codes. Keep dataset version, date and hashes when permitted. Limit access by role; secrets, keys, participant data and non-redistributable texts do not go into public logs. Do not present anonymization as a guarantee if reidentification is possible. Removals and retention follow the pertinent permissions and standards.

## 4. Review and publication package

Freeze a package with START_HERE (question, version, scope and order), protocol and amendments, method, authorized evidence and results, code/commands, gate decisions, citation audit, limitations and SHA-256 manifest. Include only material whose distribution has been authorized. The manifest omits itself and uses relative paths; verify after extracting into a clean directory. A correction creates a new version and erratum; it does not alter the previous package. A report from an audited model is not an independent review report. Check the venue's current requirements before submitting.

## 5. Maintenance and resumption

At the start, check STATUS, ROADMAP, protocol and decisions. Update only changes. STATUS contains question, profile, phase, current conclusions and limits, open items, counts per unit, gate status and last search. ROADMAP contains task, product, criterion, effort, dependencies and return trigger. HANDOFF indicates minimum files, configuration, last decision, budget and next increment. Revalidate dependencies after a change of criterion, model, source version or analysis. Do not erase history to make counts match; reconcile with exports and adjudications.
