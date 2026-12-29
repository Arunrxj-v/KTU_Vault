#!/bin/bash
SSH="ssh -i /home/arun/.ssh/amd_ktu_ed25519 -o IdentitiesOnly=yes -o BatchMode=yes"
SRC_STATE="admin@server.tailda589d.ts.net:/home/admin/ktu-amd/project/audit/extraction_repair/state/"
DST_STATE="/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep/audit/extraction_repair/state/"
SRC_FIG="admin@server.tailda589d.ts.net:/home/admin/ktu-amd/project/data/extracted-figures/"
DST_FIG="/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep/data/extracted-figures/"
while true; do
  rsync -a -e "$SSH" --include='*/' --include='*.json' --exclude='*' "$SRC_STATE" "$DST_STATE" 2>/dev/null
  rsync -a --ignore-existing -e "$SSH" "$SRC_FIG" "$DST_FIG" 2>/dev/null
  sleep 90
done
