"""Reversible migration: extraction provenance fields on ``questions``.

Phase 1.1 adds four nullable provenance columns to ``questions``:

* ``bbox`` (JSON)            - bounding box of the extracted question in the
                                source PDF/image, when available.
* ``ocr_confidence`` (Float) - OCR confidence for the extracted text.
* ``marks_source`` (String(24)) - origin of the marks value:
                                ``extracted`` / ``inferred`` / ``verified``.
* ``extraction_version`` (String(32)) - parser/extractor version that
                                produced the row.

The migration is idempotent: every statement uses ``IF NOT EXISTS`` /
``IF EXISTS`` so it can be re-run safely.  It never drops data; ``downgrade``
only removes the four columns added here.

Run::

    python database/migrations/0001_question_extraction_provenance.py

or import and call ``upgrade(engine)`` / ``downgrade(engine)``.
"""

from __future__ import annotations

import os
from typing import Any

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine


REVISION = "0001_question_extraction_provenance"
DOWN_REVISION: str | None = None


_UPGRADE_STATEMENTS = (
    "ALTER TABLE questions ADD COLUMN IF NOT EXISTS bbox JSON",
    "ALTER TABLE questions ADD COLUMN IF NOT EXISTS ocr_confidence DOUBLE PRECISION",
    "ALTER TABLE questions ADD COLUMN IF NOT EXISTS marks_source VARCHAR(24)",
    "ALTER TABLE questions ADD COLUMN IF NOT EXISTS extraction_version VARCHAR(32)",
)

_DOWNGRADE_STATEMENTS = (
    "ALTER TABLE questions DROP COLUMN IF EXISTS extraction_version",
    "ALTER TABLE questions DROP COLUMN IF EXISTS marks_source",
    "ALTER TABLE questions DROP COLUMN IF EXISTS ocr_confidence",
    "ALTER TABLE questions DROP COLUMN IF EXISTS bbox",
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

    parser = argparse.ArgumentParser(description="Apply/revert extraction provenance migration")
    parser.add_argument("action", choices=("upgrade", "downgrade"), nargs="?", default="upgrade")
    args = parser.parse_args()
    if args.action == "upgrade":
        upgrade()
    else:
        downgrade()
    print(f"{args.action}: {REVISION} applied")


if __name__ == "__main__":
    main()
