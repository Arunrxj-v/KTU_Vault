"""Serve synthetic publication data on loopback for HTTP and mobile checks."""

import argparse
from contextvars import ContextVar
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import uvicorn
from sqlalchemy import create_engine, event
from sqlalchemy.orm import Session


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8300)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    sys.path[:0] = [str(root / "backend"), str(root / "tests")]
    with TemporaryDirectory(prefix="ktu-publication-fixture-") as directory:
        os.environ.update(APP_ENV="test", RESTRICT_LEGACY_CONTENT="true", DATA_DIR=directory)
        from app.db import Base, get_db
        from app.main import app
        from conftest import seed
        from test_publication import approve_fixture

        database = Path(directory) / "fixture.sqlite"
        engine = create_engine(f"sqlite:///{database}")
        Base.metadata.create_all(engine)
        with Session(engine) as db:
            seed.__wrapped__(db)
            approve_fixture(db)

        def fixture_db():
            with Session(engine) as db:
                yield db

        queries = ContextVar("fixture_queries", default=None)

        @event.listens_for(engine, "before_cursor_execute")
        def count_sql(*_):
            count = queries.get()
            if count is not None:
                count[0] += 1

        @app.middleware("http")
        async def timing_header(request, call_next):
            count = [0]
            token = queries.set(count)
            try:
                response = await call_next(request)
                response.headers["X-Fixture-Queries"] = str(count[0])
                return response
            finally:
                queries.reset(token)

        app.dependency_overrides[get_db] = fixture_db
        uvicorn.run(app, host="127.0.0.1", port=args.port, access_log=False)


if __name__ == "__main__":
    main()
