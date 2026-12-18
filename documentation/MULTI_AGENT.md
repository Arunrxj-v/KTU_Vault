# Multi-Agent Orchestration

OpenCode subagents are used to run independent academic tasks concurrently. The main
agent is the orchestrator; it owns the database, shared source files and integration.

## Concurrency model

- Subagents run as background child sessions (`subagent` tool) - several can run at once.
- Start with **4** concurrent agents; raise the limit only if the provider and the server
  remain stable.
- Each agent has a **disjoint scope** and its own staging/batch directory.

## Task registry

| Task | Scope | Owner | Status |
|---|---|---|---|
| Author CST301 answers | Subject CST301 only | answer agent | in progress |
| Author CST307 answers | Subject CST307 only | answer agent | in progress |
| Collect ECE curriculum + papers | Branch ECE, schemes 2016/2019/2024 | branch agent | in progress |
| Collect ME curriculum + papers | Branch ME, schemes 2016/2019/2024 | branch agent | in progress |

Statuses: pending · in progress · completed · failed · requires review.

## Isolation rules

1. **No concurrent writes to the database.** Subagents produce files; the orchestrator
   validates and loads them (`scripts/load_authored_answers.py`).
2. **No source-file edits by subagents.** Only the orchestrator changes application code.
3. **Separate directories:** `data/generated-answers/agents/<subject>/` and
   `data/raw-stage/<branch>/`.
4. **Shared-subject deduplication:** the central `subjects` registry (scheme-aware code)
   decides ownership. A subject already registered is skipped by branch agents and
   referenced instead.
5. **Checksums and unique constraints** prevent duplicate documents, papers and subjects.
6. **Idempotent loaders** allow safe retries after interruption.

## Failure and recovery

- Each agent checkpoints per batch and writes a report.
- Tasks can be retried up to 3 times; after that they are marked failed/requires review.
- The orchestrator re-runs only the missing batches (loaders skip existing answers).

## Throughput

Measure completed questions per minute from the progress report, not from the number of
agents. Increase concurrency only when the measured rate improves without failures.
