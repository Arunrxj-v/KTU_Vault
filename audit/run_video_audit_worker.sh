#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
run_dir=audit/video-recommendation-run
args=(--run-dir "$run_dir" --search-budget "${KTU_VIDEO_SEARCH_BUDGET:-90}"
      --daily-api-units "${KTU_VIDEO_DAILY_UNITS:-9000}")
if [[ -f "$run_dir/authorized-evidence.jsonl" ]]; then
  args+=(--evidence "$run_dir/authorized-evidence.jsonl")
fi
if [[ -f "$run_dir/content-reviews.jsonl" ]]; then
  args+=(--reviews "$run_dir/content-reviews.jsonl")
fi
exec .venv/bin/python audit/audit_video_recommendations.py "${args[@]}"
