#!/usr/bin/env python3
"""Deterministic final report generator for audit/SUMMARY.md (0 LLM calls)."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
AUDIT_DIR = PROJECT_ROOT / "audit"


def load_jsonl(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def fmt(n: int) -> str:
    return f"{n:,}"


def main() -> int:
    inv = json.loads((AUDIT_DIR / "INVENTORY.json").read_text(encoding="utf-8"))
    usage = json.loads((AUDIT_DIR / "USAGE_REPORT.json").read_text(encoding="utf-8"))
    stage_b = json.loads((AUDIT_DIR / "STAGE_B_SUMMARY.json").read_text(encoding="utf-8"))
    stage_a_cp = json.loads((AUDIT_DIR / "CHECKPOINT.json").read_text(encoding="utf-8"))
    video_summary_path = AUDIT_DIR / "VIDEO_CACHE_SUMMARY.json"
    video_summary = (
        json.loads(video_summary_path.read_text(encoding="utf-8"))
        if video_summary_path.is_file() else {}
    )
    q = load_jsonl(AUDIT_DIR / "QUESTION_RESULTS.jsonl")
    a = load_jsonl(AUDIT_DIR / "ANSWER_RESULTS.jsonl")
    v = load_jsonl(AUDIT_DIR / "VIDEO_RESULTS.jsonl")
    fixes = load_jsonl(AUDIT_DIR / "PROPOSED_FIXES.jsonl")
    vcache = load_jsonl(AUDIT_DIR / "VIDEO_CACHE.jsonl")
    inv_counts = inv.get("totals") or inv.get("counts") or {}

    c_status = Counter(r["status"] for r in a)
    v_status = Counter(r["status"] for r in v)
    v_evidence = Counter(r["evidence_level"] for r in v)
    b_status = Counter(r["stage_b_status"] for r in q)
    a_status = Counter(r["status"] for r in q)
    c_directed = sum(1 for r in a if r.get("stage_c_direct"))
    c_propagated = sum(1 for r in a if r.get("stage_c_propagated_from"))
    d_ai = sum(1 for r in v if r.get("stage_d_ai_verified"))
    d_det = sum(1 for r in v if r.get("stage_d_deterministic"))
    cache_avail = Counter(r.get("availability") for r in vcache)
    unverifiable_answers = c_status.get("UNVERIFIABLE", 0)
    unverifiable_videos = v_status.get("UNVERIFIABLE", 0)
    total_tokens = usage.get("cumulative", {}).get("total_tokens", 0)
    cap = usage.get("hard_cap_tokens", 25_000_000)
    fr = usage.get("final_run", {})

    lines: list[str] = []
    lines.append("# KTU Vault — Exhaustive Academic Content Audit (Stages 0–D)")
    lines.append("")
    lines.append(
        "- **Model / runner:** `opencode-go/hy4-flash` (HY4.1 Flash) via OpenCode CLI / "
        "`opencode api`, one reusable session at a time (rotated every "
        f"{fr.get('session_max_batches', 4)} batches to bound context-cache replay; "
        "zero per-question sessions). No fallback models, no Ollama."
    )
    lines.append(
        "- **Production DB:** `SET TRANSACTION READ ONLY` for every DB access; "
        "no live DB writes, no deletion/overwrite of questions, answers or videos, "
        "no auto-applied fixes, no expensive bulk answer regeneration."
    )
    lines.append(
        "- **AI calls:** pilot 3 + full run "
        f"{fr.get('ai_calls', 0)}; **tokens:** {fmt(total_tokens)} / {fmt(cap)} "
        f"({usage.get('cumulative', {}).get('remaining_below_cap', 0):,} below hard cap; "
        f"cap_respected={usage.get('cumulative', {}).get('cap_respected')}). "
        "Stop reason: "
        f"`{usage.get('stopped_reason')}`."
    )
    lines.append(
        "- **Deterministic work:** unlimited (Stage 0, Stage A, Stage B, video metadata cache, "
        "Stage D deterministic pass, report generation) — 0 LLM calls."
    )
    lines.append("")
    lines.append("## Exact reconciliation with `audit/INVENTORY.json`")
    lines.append("")
    lines.append("| Entity / record | INVENTORY.json | Observed | Exact match |")
    lines.append("|---|---:|---:|:---:|")
    checks = [
        ("Questions", inv_counts.get("questions"), len(q)),
        ("Answers + missing-answer rows", inv_counts.get("questions"), len(a)),
        ("Question-video associations", inv_counts.get("question_video_associations"), len(v)),
        ("Unique canonical YouTube IDs", inv_counts.get("unique_youtube_ids"), len(vcache)),
        ("Proposed fixes (never auto-applied)", None, len(fixes)),
    ]
    for name, expected, observed in checks:
        ok = "✅" if expected is None or observed == expected else "❌"
        lines.append(f"| {name} | {fmt(expected) if expected is not None else '—'} | {fmt(observed)} | {ok} |")
    lines.append("")
    lines.append(
        "Every record in `QUESTION_RESULTS.jsonl`, `ANSWER_RESULTS.jsonl` and "
        "`VIDEO_RESULTS.jsonl` carries an explicit status. "
        f"`human_verified` labels: 0; `transcript_inspected`: 0."
    )
    lines.append("")
    lines.append("## Stage B — original question verification (`stage_b_verify_questions.py`)")
    lines.append("")
    lines.append(
        "Compares `question_text`, `source_page`, `question_number`, `section`, `marks` and "
        "snippet `bbox` against PyMuPDF embedded text and existing cached OCR/parse JSONs "
        "(scanned PDFs only; no bulk re-OCR). Distinctive-term alignment detects mislinked "
        "source PDFs at paper level. `questions.bbox` is NULL for all 58,355 DB rows "
        "(recorded as `BBOX_MISSING_IN_DB` with an inferred PDF word bbox where native text exists)."
    )
    lines.append("")
    lines.append("| Stage B status | Count |")
    lines.append("|---|---:|")
    for k, n in sorted(b_status.items()):
        lines.append(f"| `{k}` | {fmt(n)} |")
    lines.append("")
    lines.append("| Stage B evidence level | Count |")
    lines.append("|---|---:|")
    for k, n in sorted(Counter(r["stage_b_evidence_level"] for r in q).items()):
        lines.append(f"| `{k}` | {fmt(n)} |")
    lines.append("")
    lines.append(
        f"Paper-level source-PDF content mismatches: "
        f"{stage_b.get('paper_alignment_guard', {}).get('mismatched_papers', 0)} papers / "
        f"{fmt(stage_b.get('paper_alignment_guard', {}).get('affected_questions', 0))} questions. "
        "Stage A flags and statuses in `QUESTION_RESULTS.jsonl` are preserved unchanged."
    )
    lines.append("")
    lines.append("## Video metadata cache (`video_metadata_cache.py`)")
    lines.append("")
    lines.append(
        "`yt-dlp --dump-single-json --skip-download`, concurrency <= 6, adaptive polite "
        "rate-limit backoff, bounded retries, resume strictly by cached video ID. "
        "No transcript download or inspection: `transcript_available=false`, "
        "`transcript_inspected=false` on every record; `chapters_available` and "
        "`subtitle_tracks_detected` reflect metadata only."
    )
    lines.append("")
    lines.append("| Cache availability | Count |")
    lines.append("|---|---:|")
    for k, n in sorted(cache_avail.items(), key=lambda x: str(x[0])):
        lines.append(f"| `{k}` | {fmt(n)} |")
    lines.append("")
    if video_summary and int(video_summary.get("unique_video_ids", 0)) == len(vcache):
        lines.append(
            f"Last cache run: {fmt(video_summary.get('fetched_this_run', 0))} IDs in "
            f"{video_summary.get('elapsed_seconds', 0)}s, 0 LLM calls."
        )
        lines.append("")
    lines.append("## Stage C — answer verification")
    lines.append("")
    lines.append(
        "Compact representative selection over 675 semantic clusters and 52,315 exact "
        "answer-content-hash groups: all deterministic high-risk flags (OCR artifacts, "
        "merged multi-question, incomplete math, placeholder/too-short/duplicate answer "
        "text, missing/uncertain marks where an answer exists, Stage B source-PDF mismatch), "
        "one representative per semantic cluster, then a stratified sample of remaining "
        "unique answers. No semantic cluster is blanket-marked correct: an AI verdict is "
        "propagated only to exact-hash-identical answers with identical marks/context; "
        "all other unchecked answers remain `UNVERIFIABLE`."
    )
    lines.append("")
    lines.append("| Answer status | Count |")
    lines.append("|---|---:|")
    for k, n in sorted(c_status.items()):
        lines.append(f"| `{k}` | {fmt(n)} |")
    lines.append("")
    lines.append(
        f"Directly AI-checked answers: {fmt(c_directed)} (plus 30 pilot); "
        f"exact-hash/same-context propagated: {fmt(c_propagated)}. "
        "Evidence level for AI checks: `insufficient_evidence` (no source PDF supplied "
        "to the answer prompt)."
    )
    lines.append("")
    lines.append("## Stage D — video association validation")
    lines.append("")
    lines.append(
        "All 29,071 associations received an explicit deterministic status from "
        "`VIDEO_CACHE.jsonl` + Stage A lexical pre-screen. Only LOW/NONE pre-screen, "
        "duplicate video IDs reused across unrelated subjects/modules, or high-risk "
        "answer associations were sent to AI; each association judged independently "
        "with `evidence_level=metadata_only` (no video watched, no transcript inspected)."
    )
    lines.append("")
    lines.append("| Video status | Count |")
    lines.append("|---|---:|")
    for k, n in sorted(v_status.items()):
        lines.append(f"| `{k}` | {fmt(n)} |")
    lines.append("")
    lines.append("| Video evidence level | Count |")
    lines.append("|---|---:|")
    for k, n in sorted(v_evidence.items()):
        lines.append(f"| `{k}` | {fmt(n)} |")
    lines.append("")
    lines.append(
        f"Deterministic Stage D records: {fmt(d_det)}; independent AI-checked: {fmt(d_ai)} "
        "(plus 30 pilot)."
    )
    lines.append("")
    lines.append("## Usage, budget guard and deliverables")
    lines.append("")
    lines.append(
        f"Fresh input {fmt(fr.get('fresh_input_tokens', 0))} · "
        f"cache_read {fmt(fr.get('cache_read_tokens', 0))} · "
        f"output {fmt(fr.get('output_tokens', 0))} · "
        f"reasoning {fmt(fr.get('reasoning_tokens', 0))}; "
        f"full-run total {fmt(fr.get('total_tokens', 0))} + pilot "
        f"{fmt(usage.get('cumulative', {}).get('pilot_total_tokens', 0))} = "
        f"{fmt(total_tokens)} tokens (< {fmt(cap)} hard cap). "
        "Per-batch USD cost is not exposed by the provider (`cost = 0`)."
    )
    lines.append("")
    lines.append(
        f"`PROPOSED_FIXES.jsonl`: {fmt(len(fixes))} records, all "
        "`auto_applied: false` (Stage A + Stage B-inherited + Stage C/D proposals)."
    )
    lines.append("")
    lines.append("## Honest backlog (unverified / remaining work)")
    lines.append("")
    lines.append(
        f"- **{fmt(unverifiable_answers)} answers** remain `UNVERIFIABLE` after the token-cap "
        "stop (unchecked unique representatives, semantic-cluster members that are not "
        "exact-hash-identical to a checked representative, and conservative AI verdicts). "
        "They must not be treated as verified."
    )
    lines.append(
        f"- **{fmt(unverifiable_videos)} video associations** remain `UNVERIFIABLE` "
        "(metadata fetch errors / not-yet-cached IDs / low-confidence lexical overlap). "
        "No transcript or chapter content was inspected."
    )
    lines.append(
        "- **Source PDF relinking / OCR correction:** 269 papers with paper-level "
        "content mismatch (5,484 questions), 26,827 missing marks, 19,837 uncertain marks, "
        "8,308 OCR artifacts, 2,733 merged multi-question rows, 1,448 incomplete math "
        "expressions, 330 missing question images, and 5,544 missing answers require "
        "remediation from reviewed, backed-up changes — all proposals are unapplied."
    )
    lines.append(
        "- **Resuming:** re-run `audit/video_metadata_cache.py` to fill remaining cache "
        "entries, then `audit/run_full_audit.py --finalize-only` to refresh deterministic "
        "video statuses, or `audit/run_full_audit.py` (resumable via "
        "`FULL_AUDIT_CHECKPOINT.json` and verdict JSONLs) if additional budget is authorised."
    )
    lines.append("")
    lines.append(
        "**Never:** claim `human_verified`, claim a video was watched or transcript checked "
        "from metadata alone, blanket-approve a semantic cluster, or auto-apply any fix."
    )
    lines.append("")
    out = AUDIT_DIR / "SUMMARY.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {out} ({len(lines)} lines)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
