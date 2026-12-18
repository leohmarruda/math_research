# Quarterly guideline review

Run about every three months (next due: 2027-03-18), or earlier if `PENDING.md` has five or more open entries or any `high` one. Use Opus in Claude Code; in Codex, use the appropriate model under the Codex addendum and record the model actually used. The reviewer drafts; the author approves before any guideline is changed.

## Steps

1. **Inventory.** List every guideline file with its version. Check each file named in the root `CLAUDE.md` table and in `README.md` exists at the stated version. Report mismatches.
2. **Stale references.** Search `AI_research/` (root and project `CLAUDE.md` / `AGENTS.md` files, excluding `ARCHIVE/` and `_*`) for any guideline file name that no longer exists.
3. **Internal consistency.** Within each area, check strategy, prompt, file organization and evaluation documents for contradictions, applying the stated precedence. Check prompts are under 8,000 characters.
4. **Pending log.** Read `PENDING.md`. Group open entries by file. For each group, propose a concrete change or recommend declining, with the reason.
5. **External drift.** Check the parts that go stale fast: model names, tiers and prices in `operations/model_compute_policy_*`; tool behaviour and paths in `SHARED/`; reporting standards cited in the strategies; `research_tools_*.csv` and `search_sources_*.csv`. Use web search only for facts that need it.
6. **Usage check.** In recent project `reports/` and STATUS files, note guidelines that were ignored, worked around or never cited. Those are candidates for simplifying or removal.

## Output

Write `GUIDELINES/reviews/review_YYYY-MM-DD.md` with: findings per step, a ranked list of proposed changes (file, current version, new version, exact change, evidence), and what was not checked. Do not edit any guideline file and do not bump versions.

## After author approval

Follow "Changing a guideline" in `README.md`: raise the version in the file name and header, update every reference (area documents, root `CLAUDE.md` table, project `CLAUDE.md` / `AGENTS.md`), run the audit calculator test if relevant. Move the addressed entries in `PENDING.md` to Resolved. Commit in this repository. Update the "next due" date above.
