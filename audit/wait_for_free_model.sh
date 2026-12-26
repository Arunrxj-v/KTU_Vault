#!/usr/bin/env bash
# Probe exactly one free model at a time until one recovers, then launch the
# single-model failover runner exclusively on the recovered model.
set -u
cd /home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep
LOG=/tmp/opencode/free_model_recovery.log
: > "$LOG"
while true; do
  for KEY in beam iceman; do
    OUT=$(.venv/bin/python - "$KEY" 2>/dev/null <<'PY'
import sys,json,time
sys.path.insert(0,'audit')
import run_job_queue as rq
key=sys.argv[1]
s=rq.OpenCodeWorkerSession(key)
sid=s._unwrap(s._api('session.create',{
 "title":"KTU Model Availability Probe","agent":"plan","model":s.model_ref,
 "location":{"directory":str(rq.PROJECT_ROOT)},
 "permissions":[{"action":"*","resource":"*","effect":"deny"}]
}))['id']
s._api('session.prompt',{'id':f'msg_{int(time.time()*1000)}','text':'Return ONLY {"verdicts":[]}','resume':True},{'sessionID':sid})
s._api('experimental.session.wait',params={'sessionID':sid})
d=s._unwrap(s._api('session.message.list',params={'sessionID':sid,'type':'assistant','order':'desc','limit':'5'}))
retry=(d[0].get('retry') or {}) if d else {}
if retry.get('status')==429 or (retry.get('error') or {}).get('type')=='provider.rate-limit':
    print(key+':RATE_LIMITED:'+str(retry.get('retryAfterMs')))
else:
    print(key+':READY')
PY
)
    LINE="$(date -u +%FT%TZ) $OUT"
    echo "$LINE" | tee -a "$LOG"
    if [[ "$OUT" == *":READY" ]]; then
      echo "$(date -u +%FT%TZ) STARTED_FAILOVER_MODEL=${KEY}" | tee -a "$LOG"
      nohup .venv/bin/python audit/single_model_failover.py --start-model "$KEY" --concurrency 8 > /tmp/opencode/single_model_failover_recovery.log 2>&1 &
      exit 0
    fi
  done
  sleep 300
done
