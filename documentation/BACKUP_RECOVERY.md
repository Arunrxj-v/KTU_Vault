# Backup & Recovery

## What to back up

1. **PostgreSQL** - all application data (users, progress, questions, answers).
2. **`data/`** - original academic documents and processed artifacts (re-downloadable but
   expensive to rebuild).
3. **`.env`** - deployed configuration (store securely, never in git).

## Database backup

```bash
cd /home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep
mkdir -p backups
docker exec ktu-supplyprep-db-1 pg_dump -U supplyprep -Fc supplyprep \
  > backups/supplyprep-$(date +%Y%m%d-%H%M).dump
```

Scheduled example (crontab, not installed automatically):

```cron
15 2 * * * cd /home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep && docker exec ktu-supplyprep-db-1 pg_dump -U supplyprep -Fc supplyprep > backups/supplyprep-$(date +\%Y\%m\%d).dump
```

## Dataset backup

```bash
tar czf backups/data-$(date +%Y%m%d).tar.gz data/ documentation/
```

## Restore

```bash
# stop writers
docker compose stop backend worker

# database
docker exec -i ktu-supplyprep-db-1 pg_restore -U supplyprep -d supplyprep --clean --if-exists \
  < backups/supplyprep-YYYYMMDD-HHMM.dump

# dataset (if needed)
tar xzf backups/data-YYYYmmdd.tar.gz

docker compose start backend worker
curl -s http://localhost:8000/api/health
```

## Verification after restore

1. `/api/health` returns `database: true`.
2. Admin coverage page matches the last coverage report.
3. Sign in and confirm progress counts for a known user.
4. Re-run `.venv/bin/python -m pytest tests/ -q`.

## Retention suggestion

Keep 7 daily, 4 weekly and 6 monthly dumps. Backups live outside the database volume so a
volume loss cannot destroy both copies.
