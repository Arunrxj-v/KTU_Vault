#!/usr/bin/env bash
# Bounded, resumable video-quality batch worker (safe for arunhplap / AMD host).
# Uses only opencode-go/deepseek-v4.1-flash via audit/deepseek_quality_review.py.
# State lives in audit/video-quality-run/quality.sqlite; rerunning resumes safely.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

LIMIT="${LIMIT:-10}"
PRIORITY="${PRIORITY:-reported}"
MAX_HEIGHT="${MAX_HEIGHT:-720}"
DAILY_API_UNITS="${DAILY_API_UNITS:-8000}"
LOG_DIR="${LOG_DIR:-audit/video-quality-run/logs}"
mkdir -p "$LOG_DIR"
TS="$(date -u +%Y%m%dT%H%M%SZ)"
LOG="$LOG_DIR/batch-mappings-${TS}.log"
echo "$LOG" > /tmp/ktu-video-quality-last-batch.log

export PATH="$HOME/.local/bin:$PATH"
export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1

EXTRA=()
if [[ "${SKIP_SYNC:-0}" == "1" ]]; then
  EXTRA+=(--skip-sync)
fi

nice -n 19 ionice -c3 "${PYTHON:-.venv/bin/python3}" -u \
  audit/quality_pipeline_cli.py batch-mappings \
  --limit "$LIMIT" --priority "$PRIORITY" --max-height "$MAX_HEIGHT" \
  --daily-api-units "$DAILY_API_UNITS" "${EXTRA[@]}" >> "$LOG" 2>&1
echo "EXIT:$?" >> "$LOG"
