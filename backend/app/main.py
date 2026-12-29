from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from starlette.middleware.sessions import SessionMiddleware

from app.config import get_settings
from app.db import engine
from app.routers import admin, auth, catalog, me, notes, questions, study, video_quality

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield


app = FastAPI(
    title="KTU Vault API",
    version="0.1.0",
    description="Supplementary examination preparation platform for KTU B.Tech students.",
    lifespan=lifespan,
)

# Authlib stores the OAuth state/nonce in request.session during the Google
# redirect flow, so Starlette's signed-cookie session middleware is required.
app.add_middleware(
    SessionMiddleware,
    secret_key=settings.session_secret,
    session_cookie="supplyprep_oauth_state",
    same_site="lax",
    https_only=settings.is_production,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api = "/api"
for router in (auth.router, catalog.router, questions.router, me.router,
               study.router, notes.router, admin.router, video_quality.router):
    app.include_router(router, prefix=api)

figures_dir = settings.data_dir / "extracted-figures"
figures_dir.mkdir(parents=True, exist_ok=True)
app.mount("/figures", StaticFiles(directory=figures_dir), name="figures")


@app.get("/api/health")
def health():
    db_ok = True
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
    except Exception:
        db_ok = False
    return {"status": "ok" if db_ok else "degraded", "database": db_ok,
            "app": settings.app_name, "env": settings.app_env}
