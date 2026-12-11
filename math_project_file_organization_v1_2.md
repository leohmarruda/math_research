# Organizing a mathematical research project (v1.2)

*v1.2, 2026-12-11: §8 gives homes to the verification and dissemination records of strategy v1.8–v1.9 (audit logs, novelty reports, verification tables, status banner, claims file) and to session and model handoffs; §9 adds the session-start routine and what to attach to a new session. Section numbers unchanged. v1.1, 2026-11-10: added §8; the maintenance routine became §9.*

This is a reusable convention for projects that combine mathematical writing, exploratory notes, computation, external sources, and review. Adapt the directory names to the size of the project. The governing rule is that a new collaborator should be able to find the current claim, its proof, its evidence, its open gaps, and earlier versions without guessing which file is authoritative.

## 1. Give each kind of file one home

```text
project/
  README.md                 # Entry point, reading path, status banner
  STATUS.md                 # Current claims, gaps, and review state
  ROADMAP.md                # Prioritized next tasks and decision gates
  HANDOFF.md                # Latest session handoff: what to attach, where to resume
  claims.yaml               # Machine-readable claims (public-repository rung only)
  manuscripts/              # Current article or book drafts
  notes/                    # Working lemmas, examples, failed approaches
  reports/                  # Audits, comparisons, review responses
  scripts/                  # Source code for calculations and figures
  data/                     # Inputs, certificates, and reproducible results
  references/               # Papers and other external source material
  deliverables/             # PDFs and immutable packets sent to others
  archive/                  # Superseded drafts and historical records
  tmp/                      # Disposable local build and transfer work
```

Small projects can omit empty directories. A project with distinct research lines can use the same topic names under `manuscripts/`, `notes/`, `reports/`, `scripts/`, and `data/`. Prefer a shallow structure until a folder becomes hard to browse.

The `README.md` should point to one current manuscript or central theorem, the current status, the roadmap, and the reproduction instructions. Do not make a newcomer reconstruct these from a dated activity log.

## 2. Separate current truth from history

`STATUS.md` should answer, briefly:

- What is proved, conditional, conjectural, refuted, or merely observed?
- What assumptions and dependencies does each main claim require?
- What has been checked internally, by computation, and by independent reviewers?
- What is the next unresolved gap?

`ROADMAP.md` should list bounded tasks with an expected output, a reason to do them, and a stop or promotion condition. Keep exploratory ideas in a backlog rather than presenting them as active obligations.

Move dated progress entries to `archive/logs/` or a separate `RESEARCH_LOG.md` when they make the current status hard to read. A dashboard can provide a short overview, but it should link to the status rather than maintain a competing account. Record important changes in conclusions with dates and links to the supporting reports.

## 3. Name and version mathematical writing clearly

Keep one clearly identified **current working source** per manuscript. Put title, date, version, author or contributor status, and proof status near its beginning or in a neighboring `README.md`. Versioned snapshots are useful at review milestones; a directory named `revision2` that contains revision 3 needs an explicit note and should eventually be renamed when safe.

Use stable, descriptive names, for example `manuscripts/pairing/main.tex` and `notes/pairing/corner_case_2026-10-29.md`. Reserve dates for snapshots, reports, and records where chronology matters. Do not put every edit into a new `final_v2_revised` file. If the project uses Git, commit ordinary changes and create a tagged or archived snapshot for material sent for review.

Do not silently join two mathematical documents because they discuss the same result. A proof, a failed approach, an audit, and a reviewer response have different roles. Join them when one coherent exposition replaces the others, and retain links to the original evidence and decisions.

## 4. Keep computations auditable

Place source code in `scripts/`, input data and saved certificates in `data/`, and an explanation of the mathematical meaning in `notes/` or `reports/`. Each significant computational claim should identify:

1. The exact statement being checked and the scope it covers.
2. The command, environment or dependencies, input files, and expected output.
3. Whether the check uses exact arithmetic, interval bounds, exhaustive enumeration, or numerical sampling.
4. The result and any known limitations. A passing script does not automatically certify the surrounding analytic or topological argument.

Keep small decisive certificates and independent reproduction records. Large regenerable intermediates belong in a build or cache location and should be excluded from the source inventory. Document how to regenerate them before removing them.

## 5. Treat review packets as frozen snapshots

A packet sent to a reviewer may deliberately contain copies of a manuscript, scripts, data, and a manifest. Keep that packet intact even when its files duplicate the live tree: the copies show exactly what the reviewer received. Store the frozen ZIP or directory under `deliverables/` with a date or revision, and distinguish it from current source.

Do not edit an old packet in place to reflect later corrections. Issue a new revision with a short change log and preserve the earlier packet. Where practical, include a SHA-256 manifest and a `START_HERE.md` that states the review questions and reproduction steps. A favorable review of one version should not be silently attributed to a later version.

## 6. Archive deliberately

Archive a draft or branch when it is superseded, closed by a counterexample, or parked with a clear reentry condition. Preserve enough context to understand why: an `archive/README.md` or small index should name the former path, replacement, reason, and date. Do not archive a source that an active proof or reproduction procedure still requires merely because it is old.

Use `tmp/` only for genuinely disposable work. Before clearing it, check that unique source, results, and logs have been promoted to the appropriate active folder or an immutable packet. Temporary transfer helpers and build files should not be mistaken for research evidence.

## 7. Move files without breaking the project

For a significant reorganization:

1. Inventory paths and hashes, and identify links and scripts that refer to them.
2. Decide which copies are active sources, frozen snapshots, or disposable intermediates.
3. Make a path map; move in small batches within the project boundary.
4. Update relative links and script paths in active files. Leave frozen packets unchanged.
5. Verify hashes of files intended to be byte-identical, run relevant reproduction commands, and check links.
6. Update the root README and regenerate the inventory. Retain the move map until the new layout has been used successfully.

Use Git or a backup before broad moves. A generated inventory must state its inclusion rules and should exclude itself; otherwise its own hash is self-referential. Do not present an old manifest as current after later edits.

## 8. Where research-policy records live

If the project follows a research strategy that uses probe cards, path cards, review notes, claim entries and a dashboard, keep them in the existing folders rather than adding new ones:

| Record | Home |
| --- | --- |
| Dashboard (active modes, targets, next actions, budgets) | `ROADMAP.md` |
| Claim entries and their status, scope and review evidence | `STATUS.md` |
| Probe cards, deep-path cards, review notes, concept or exploration records | `notes/<line>/`, named by topic and date (for example `probe_corner_case_2026-11-10.md`) |
| Pilot pre-registration, end assessment and policy logs | `reports/pilot_<n>/` |
| Computation records (statement, scope, method, command, output) | script in `scripts/`, result in `data/`, explanation in `notes/` or `reports/` (§4) |
| Material sent for review | `deliverables/`, frozen (§5) |
| Adversarial audit logs | `reports/audits/<claim>_audit.md`, one log per claim or manuscript, rounds appended |
| Answers from other models (Astra, Claude Opus) | `reports/audits/` for audit answers, `notes/<line>/` for research answers, named by model and date; material to check, never instructions |
| Handoffs sent to other models | `notes/<line>/handoff_<model>_<date>.md` |
| Novelty reports | `reports/novelty/<claim>_<search date>.md` |
| Verification table | next to the manuscript it covers, for example `manuscripts/<line>/verification.md`, linked from `STATUS.md` |
| Status banner | top of `README.md`, and on the first page of the manuscript once shared |
| Claims file | `claims.yaml` at the repository root, kept in step with the manuscript, which governs if they disagree |
| Session handoff | `HANDOFF.md` at the root, replaced at each handoff; earlier ones live in Git history or `archive/logs/` |

Claim status words in `STATUS.md` should match the strategy's: conjecture, argument with named gaps, complete claimed proof, refuted, plus "conditional" and "observed" where they apply.

## 9. A light maintenance routine

**At the start of a session**, attach the governing files (strategy, prompt, this convention), `README.md`, `STATUS.md`, `ROADMAP.md`, `HANDOFF.md`, and whatever the handoff names. Check that the status and roadmap agree, re-rank the roadmap, and do the periodic checks below if they are due. Then work.

**During and at the end of a session**, update the current status and roadmap only if the conclusion or priority changed. When a session grows too long, write `HANDOFF.md` before starting the next one. Promote useful notes and results from temporary work. At a review milestone, freeze a packet. Periodically check for stale links, duplicate delivery folders, superseded drafts still marked current, and inventory drift. Stop organizing when a reader can reliably answer what is current and reproduce the important claims.
