# Deployment Guide

Target server: **Arun XP Lab** (`arunhplap`) - Ubuntu 26.04.1 LTS, 8 vCPU, 14 GB RAM,
NVIDIA GTX 1050 4 GB, 232 GB disk (131 GB free), Docker 29.10, Tailscale.

## 1. Server audit (what exists - do not disturb)

| Port | Service |
|---|---|
| 22 | SSH |
| 11434 | Ollama (localhost + Tailscale) |
| 5432 | checkr-db (unrelated Postgres) |
| 8080 | checkr nginx |
| 5001 / 8091 | roadsense backend / frontend |
| 443 / 8443 / 8444 | existing Tailscale-bound services |

Our stack deliberately uses **5433** (PostgreSQL), **6380** (Redis), **8000** (API) and
**3000** (frontend), all bound to `127.0.0.1` by default.

## 2. Private deployment (implemented)

```bash
cd /home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep
cp .env.example .env         # set SESSION_SECRET and POSTGRES_PASSWORD
docker compose up -d --build
docker compose ps
```

Verify:

```bash
curl -s http://localhost:8000/api/health           # {"status":"ok","database":true,...}
curl -sI http://localhost:3000 | head -1            # HTTP/1.1 200 OK
```

Access from another device on the Tailscale network once a proxy is approved:

- Tailscale address: `100.103.46.28`
- Choose unused ports (e.g. 3010 frontend, 8010 API) and bind to the Tailscale interface.

## 3. Public access with HTTPS (requires owner approval)

Steps that need approval/credentials and are therefore **not** performed:

1. Open firewall/ports (ufw / router).
2. Add a reverse proxy rule for a domain (e.g. `supplyprep.example.com`) to
   `127.0.0.1:3000` and `/api` to `127.0.0.1:8000`.
3. Obtain TLS certificates (Caddy or certbot).

Example standalone Caddyfile (run on a new port, do not touch the existing proxy):

```caddy
supplyprep.example.com {
    handle /api/* {
        reverse_proxy 127.0.0.1:8000
    }
    handle {
        reverse_proxy 127.0.0.1:3000
    }
}
```

With HTTPS configured, update:

- `FRONTEND_URL=https://supplyprep.example.com`
- `BACKEND_URL=https://supplyprep.example.com`
- `GOOGLE_REDIRECT_URI=https://supplyprep.example.com/api/auth/google/callback`
- `APP_ENV=production`, `DEV_AUTH_ENABLED=false`
- `NEXT_PUBLIC_API_URL=https://supplyprep.example.com` (frontend build arg)

## 4. Google OAuth setup

1. Google Cloud Console → APIs & Services → Credentials → OAuth client (Web app).
2. Authorized redirect URI(s): `http(s)://<host>/api/auth/google/callback`.
3. Put `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET` in `.env` (never in frontend code).
4. Set `ADMIN_EMAILS` to the Google accounts that should receive the admin role.

Without credentials, the sign-in page shows an explicit configuration notice and the
clearly-labelled development sign-in remains available on localhost only.

## 5. Service management

```bash
docker compose logs -f backend worker frontend
docker compose restart backend
docker compose down            # keeps volumes and data
docker compose down -v         # DESTRUCTIVE: deletes DB volume (requires approval)
```

Health checks are defined for db, redis and backend in `docker-compose.yml`; services
restart automatically (`restart: unless-stopped`).

## 6. Configuration reference

See `.env.example`. Key variables: `DATABASE_URL`, `SESSION_SECRET`, `GOOGLE_CLIENT_ID`,
`GOOGLE_CLIENT_SECRET`, `GOOGLE_REDIRECT_URI`, `DEV_AUTH_ENABLED`, `AI_PROVIDER`,
`AI_MODEL`, `AI_BASE_URL`, `AI_API_KEY`, `ADMIN_EMAILS`, `FRONTEND_URL`.
