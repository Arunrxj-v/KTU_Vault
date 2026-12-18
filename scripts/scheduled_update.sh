#!/usr/bin/env bash
# Scheduled academic dataset update.
# Intended for a user crontab entry (NOT installed automatically):
#   30 3 * * 0  /home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep/scripts/scheduled_update.sh >> logs/scheduled-update.log 2>&1
#
# Steps: discover new papers -> download only unseen URLs -> parse -> load ->
# re-cluster/score -> regenerate predictions -> refresh coverage reports.
set -euo pipefail
cd "$(dirname "$0")/.."

PY=".venv/bin/python"
echo "=== $(date -Iseconds) scheduled update start ==="

$PY scripts/download_dataset.py
$PY scripts/parse_papers.py
$PY ingestion/catalog_loader.py
$PY ingestion/paper_loader.py
$PY ingestion/analysis.py
$PY ingestion/prediction.py
$PY scripts/generate_coverage_report.py

echo "=== $(date -Iseconds) scheduled update done ==="
