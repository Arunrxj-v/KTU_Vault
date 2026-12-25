"""Reversible migration: answer verification state and error-report category.

Phase 2.1 adds two columns to ``answers``:

* ``verification_status`` (VARCHAR(32), default ``ai_generated_unverified``) -
  ``ai_generated_unverified`` / ``auto_checked`` / ``needs_review`` /
  ``human_verified``.  Only an explicit admin action may set ``human_verified``.
* ``verified_at`` (TIMESTAMPTZ, nullable) - set when a human verifies an answer.

Phase 2.4 adds ``category`` (VARCHAR(48), nullable) to ``error_reports`` so
student issue reports carry a structured reason.

Every statement is idempotent (``IF NOT EXISTS`` / ``IF EXISTS``).  ``downgrade``
only removes the columns added here; it never deletes rows or other columns.

Run::

    python database/migrations/0002_answer_verification_status.py upgrade
    python database/migrations/0002_answer_verification_status.py downgrade

or import and call ``upgrade(engine)`` / ``downgrade(engine)``.
"""

from __future__ import annotations

import os

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine


REVISION = "0002_answer_verification_status"
DOWN_REVISION = "0001_question_extraction_provenance"


_UPGRADE_STATEMENTS = (
    "ALTER TABLE answers ADD COLUMN IF NOT EXISTS verification_status "
    "VARCHAR(32) NOT NULL DEFAULT 'ai_generated_unverified'",
    "ALTER TABLE answers ADD COLUMN IF NOT EXISTS verified_at TIMESTAMPTZ",
    "UPDATE answers SET verification_status = 'ai_generated_unverified' "
    "WHERE verification_status IS NULL",
    "ALTER TABLE error_reports ADD COLUMN IF NOT EXISTS category VARCHAR(48)",
)

_DOWNGRADE_STATEMENTS = (
    "ALTER TABLE error_reports DROP COLUMN IF EXISTS category",
    "ALTER TABLE answers DROP COLUMN IF EXISTS verified_at",
    "ALTER TABLE answers DROP COLUMN IF EXISTS verification_status",
)


def _engine(engine: Engine | None = None) -> Engine:
    if engine is not None:
        return engine
    url = os.environ.get("DATABASE_URL")
    if not url:
        # Fall back to the project default for local development.
        url = "postgresql+psycopg://supplyprep:supplyprep@localhost:5433/supplyprep"
    return create_engine(url)


def upgrade(engine: Engine | None = None) -> None:
    """Apply the migration (idempotent)."""
    eng = _engine(engine)
    with eng.begin() as conn:
        for stmt in _UPGRADE_STATEMENTS:
            conn.execute(text(stmt))


def downgrade(engine: Engine | None = None) -> None:
    """Reverse the migration (idempotent)."""
    eng = _engine(engine)
    with eng.begin() as conn:
        for stmt in _DOWNGRADE_STATEMENTS:
            conn.execute(text(stmt))


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(
        description="Apply/revert answer verification and error-report category migration"
    )
    parser.add_argument("action", choices=("upgrade", "downgrade"), nargs="?", default="upgrade")
    args = parser.parse_args()
    if args.action == "upgrade":
        upgrade()
    else:
        downgrade()
    print(f"{args.action}: {REVISION} applied")


if __name__ == "__main__":
    main()
