# AI Usage & Cost

## Provider abstraction

`ai-engine/answer_engine.py` supports:

| Provider | Configuration | Cost |
|---|---|---|
| Ollama (local) | `AI_PROVIDER=ollama`, `AI_MODEL`, `AI_BASE_URL` | $0 (electricity only) |
| OpenAI-compatible | `AI_PROVIDER=openai_compatible`, `AI_API_KEY`, `AI_BASE_URL` | Provider pricing |
| None | anything else | Generation refused; questions flagged |

No paid provider is used in this deployment. `AI_MONTHLY_BUDGET_USD=0` documents that
no spending is authorised.

## Models evaluated on this hardware (GTX 1050 4 GB)

| Model | Result |
|---|---|
| qwen3:4b | Best local quality; ~60-120 s per full answer; emits private reasoning, so the engine requires a tagged final answer |
| qwen3:8b | Higher quality but slower (4 GB VRAM cannot hold it fully) |
| qwen2.5:1.5b | ~5-60 s but produced factually wrong technical details; not used for stored answers |
| gemma4:e4b | 60 s with empty output in the tested configuration; not used |

## Cost-control design

- Answers are generated once and cached in `answers`; the UI reads from the database.
- Batch generation is bounded (`--limit`) and runs in the background.
- Every answer records provider, model, prompt version and latency.
- Validation rejects too-short or malformed answers; rejected questions become review jobs.
- Regeneration only happens through an explicit admin action.

## Quality labels

`ai_generated` → `requires_review` (validation warnings) → `human_reviewed` (admin edit).
Official KTU answer keys would be labelled separately; none are present in the dataset.

## Estimated cost at scale

With a local model the marginal monetary cost is zero; the constraint is time
(~1-2 minutes/question on this GPU). Using a paid API, estimate:

`cost ≈ questions × average_tokens × provider_price_per_token`

The platform does not include an answer for every question until an operator runs the
generation worker - no content is fabricated to fill gaps.
