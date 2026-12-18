# AI Usage & Cost

## Current architecture (authoritative)

**AI is a content-preparation tool, never a runtime dependency.**

- Model answers are authored during content-preparation sessions by the OpenCode agent
  (SubQ Savant 1.4) and stored permanently in PostgreSQL (`answers`, `answer_versions`,
  `answer_references`).
- The running application (FastAPI + Next.js) only **reads** stored answers. Clicking
  "See Answer" performs a single indexed database read - no model call, no GPU use, no
  token consumption, no model-loading delay.
- Ollama / Qwen3 is **not** part of this application's runtime. The host's Ollama service
  was left untouched (other applications may use it), but KTU SupplyPrep does not call it.
- The background worker only handles dataset tasks (parsing, predictions). It refuses any
  answer-generation task.

## Authoring pipeline

| Step | Tool |
|---|---|
| List unanswered questions | `scripts/list_questions.py` |
| Author answers in batches | OpenCode agent (this model) → `data/generated-answers/batches/*.json` |
| Validate + store | `scripts/load_authored_answers.py` (validation, versioning, reuse of exact duplicates) |
| Link predicted questions | `scripts/link_predicted_answers.py` |
| Coverage report | `scripts/answer_progress_report.py` → `ANSWER_GENERATION_PROGRESS.md` |

Each stored answer records provider, model, prompt version, quality status and review status.
Answers are labelled as AI-assisted model answers, never as official KTU keys.

## Parallel execution

Independent work is distributed across concurrent OpenCode subagents:

- **Branch collection agents** (ECE, ME, ...) gather curriculum and question papers into
  separate staging directories. Shared subjects are skipped via the central registry.
- **Subject answer agents** (CST301, CST307) author answers for disjoint subjects and write
  separate batch directories. Only the orchestrator loads them into the database, so there
  are no concurrent schema or content writes.

Concurrency starts at four agents and is raised only while the provider and server remain
stable. See `documentation/MULTI_AGENT.md`.

## Cost

- No paid AI provider is used. `AI_MONTHLY_BUDGET_USD` is intentionally absent from the
  runtime configuration because the runtime makes no AI calls.
- If a paid provider is introduced for content preparation in the future, the operator must
  approve spending first; the engine supports OpenAI-compatible endpoints behind an
  explicit configuration.

## Quality labels

`ai_generated` → `requires_review` (validation warnings) → `human_reviewed` (admin edit).
Official KTU answer keys would be labelled separately; none are present in the dataset.

## Historical note

Earlier in the project, local Ollama models were evaluated for bulk generation (qwen3:4b,
qwen2.5:1.5b, gemma4:e4b). The small models produced unreliable technical content and the
larger ones were too slow on the 4 GB GPU, so that approach was abandoned. Answers produced
in those experiments are marked `requires_review` and are being replaced by authored answers.
