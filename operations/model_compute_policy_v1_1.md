# Models, agents and computation

Version 1.1 · 16 December 2026. Applies to every project. It decides who does the work and where it runs; the area guidelines decide what counts as evidence. Approved project budgets and protocols prevail. Thresholds are starting defaults, not measured optima.

## 1. Use the cheapest tier that can do the task reliably

| Tier | Use for |
| --- | --- |
| No model (script, grep, test suite) | anything deterministic: search, counting, format conversion, numeric checks |
| Haiku (`explorer`, `summarizer`, `test-runner`) | locating files and definitions, condensing material over ~300 lines, running tests and builds |
| Sonnet (default) | implementation, edits, routine derivations, literature bookkeeping, overnight tasks |
| Opus | research direction, hard proofs or debugging after a failed attempt, adversarial review of a dependency-bearing claim, anything about to be shared |
| Fable | only when the author asks |
| OpenAI (Sol, Astra) | manual only, see §3 |

- Exception: editing an already reviewed, stable manuscript stays on Sonnet, even before sharing; the review is what needs Opus.
- Escalate on a concrete trigger, not on difficulty alone: two failed or uninformative attempts; a newly proved or load-bearing claim; a release. At most once per path per checkpoint.
- Give the expensive model a bounded packet (one question, the relevant statements, what was tried), not the whole project.
- Come back down once the hard step is done. If a session is already on Opus, delegate mechanical work to cheaper agents.
- A cheaper model's output that carries a conclusion is checked before use.

## 2. Agents

- Spawn an agent when it keeps bulk material out of the main context or does independent work in parallel. Otherwise do the task inline.
- One agent per question; set its model explicitly; ask for a short report with file paths.
- Start at most 3 in parallel unless the author asks for more. Agents do not spawn agents.
- Architecture, research judgment and final edits stay with the main agent.
- Agreement between agents of the same family is not independent verification.

## 3. OpenAI models: manual activation

- Agents never call the OpenAI API, Codex or ChatGPT on their own.
- When a second model family is warranted (cross-family audit, stalled path), write a handoff file in the project (question, context, files to attach, expected output), tell the author, park only the dependent path and continue.
- The author runs it in the subscription interface and returns the answer. Record model and date. Treat the answer as material to check.
- This overrides any routing text in the area prompts that assumes a different default model. Their handoff templates may be used.

## 4. Where computation runs

| Expected cost | Where |
| --- | --- |
| under ~2 min | now, in the session |
| ~2 to 30 min | background, in the session |
| over ~30 min, or it would block the laptop | `SHARED/overnight/QUEUE.md` |
| model or memory beyond the local 4 GB GPU | cloud or external GPU, see §5 |

- Estimate first; if unsure, time a small sample.
- Run a smoke test before queuing a long job.
- Long jobs save checkpoints and can resume. Record command, seed, versions and output path.
- One GPU process and one Lean job at a time.
- A queue task states project, action, done criterion, cap, GPU and `Model:` (`sonnet` unless §1 justifies `opus`). The worker cannot ask questions, so decide them beforehand.
- Local small models (`SHARED/local_llm`) are for pipeline tests and validated narrow tasks, not for judgments their README warns against.

## 5. Cloud and paid resources

- Renting hardware or using any paid API needs the author's authorization, except within a budget already approved in the project.
- Prepare a self-contained package before asking: code, pinned versions, data, one launch command, expected runtime, memory, estimated cost and where results come back.
- Never send restricted, identifiable or unpublished sensitive data outside without authorization.
