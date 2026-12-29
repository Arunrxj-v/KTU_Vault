#!/usr/bin/env bash
# Persistent supervisor: runs OpenCode CLI with pinned DeepSeek V4.1 Flash across many turns.
set -uo pipefail
PROJECT=/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep
STATE="$PROJECT/audit/extraction_repair"
LOG="$STATE/supervisor.log"
PROMPT="$STATE/MISSION.md"
OPENCODE=/home/arun/.opencode/bin/opencode
MODEL="opencode-go/deepseek-v4.1-flash"
TITLE="KTU Vault extraction repair"
MAX_RUNS="${MAX_RUNS:-200}"

mkdir -p "$STATE"
exec 9>"$STATE/supervisor.lock"
if ! flock -n 9; then
  echo "another supervisor is already running" >&2
  exit 3
fi

sid="$(cat "$STATE/session_id.txt" 2>/dev/null || true)"
failures=0
for run in $(seq 1 "$MAX_RUNS"); do
  [ -f "$STATE/COMPLETE" ] && { echo "COMPLETE sentinel present"; exit 0; }
  [ -f "$STATE/BLOCKED.md" ] && { echo "BLOCKED sentinel present"; exit 2; }
  runlog="$(mktemp "$STATE/run-XXXXXX.log")"
  echo "=== run $run $(date -u +%FT%TZ) sid=${sid:-new} ===" >> "$LOG"
  if [ -z "$sid" ]; then
    "$OPENCODE" run --model "$MODEL" --auto --format json --title "$TITLE" "$(cat "$PROMPT")" >"$runlog" 2>&1
  else
    "$OPENCODE" run --session "$sid" --model "$MODEL" --auto --format json "Continue from the durable checkpoint in audit/extraction_repair. Do not stop until COMPLETE or a real blocker exists. Re-query DB for actual counts; apply repairs, don't just audit." >"$runlog" 2>&1
  fi
  rc=$?
  cat "$runlog" >> "$LOG"
  if [ -z "$sid" ]; then
    sid=$(grep -o '"sessionID":"[^"]*"' "$runlog" | head -1 | cut -d'"' -f4)
  fi
  echo "$sid" > "$STATE/session_id.txt"
  if [ "$rc" -eq 0 ]; then
    failures=0
    rm -f "$runlog"
    sleep 5
    continue
  fi
  failures=$((failures + 1))
  if grep -Eq 'provider.no-route|Model unavailable' "$runlog"; then
    echo "model route unavailable: $MODEL" >> "$LOG"
    rm -f "$runlog"
    exit 1
  fi
  if grep -Eq 'rate.?limit|429|slow down' "$runlog"; then
    sleep 120
  else
    sleep 30
  fi
  rm -f "$runlog"
  if [ "$failures" -ge 10 ]; then
    echo "supervisor stopped after 10 consecutive failures" >> "$LOG"
    exit 1
  fi
done
exit 0
