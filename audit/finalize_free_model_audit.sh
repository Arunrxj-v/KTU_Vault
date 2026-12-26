#!/usr/bin/env bash
# Triggered by wait_for_free_model.sh once one free model recovers.
# Runs remaining queue on that single model, then merges, validates, and commits.
set -e
cd /home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep
MODEL="$1"
.venv/bin/python audit/single_model_failover.py --start-model "$MODEL" --concurrency 8
date -u
.venv/bin/python -c "
import json,collections; print(collections.Counter(json.loads(l)['status'] for l in open('audit/JOB_QUEUE.jsonl')))
"
.venv/bin/python audit/merge_free_model_verdicts.py
.venv/bin/python - <<'PY'
import json,glob,os
jobs={json.loads(l)['job_id']:json.loads(l) for l in open('audit/JOB_QUEUE.jsonl')}
keys=[];bad=[]
for f in glob.glob('audit/job_outputs/*.jsonl'):
    jid=os.path.basename(f)[:-6]
    data=[json.loads(l) for l in open(f) if l.strip()]
    if jid in jobs:
        exp=set(jobs[jid]['dataset_scope']['record_ids']); got=set(r['verdict_key'] for r in data)
        if len(data)!=len(exp) or got!=exp: bad.append(jid)
    keys.extend(r['verdict_key'] for r in data)
print('files',len(glob.glob('audit/job_outputs/*.jsonl')),'verdicts',len(keys),'unique',len(set(keys)),'mismatches',bad)
if bad: raise SystemExit('KEY MISMATCHES: '+','.join(bad))
PY
git add -A && git commit -m "Complete full-dataset free-model audit and merge all verdicts" || true
