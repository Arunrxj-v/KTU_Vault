"""Shared paths and constants for the ingestion pipeline."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
SYLLABI_DIR = DATA_DIR / "syllabi"
PAPERS_DIR = DATA_DIR / "question-papers"
EXTRACTED_TEXT_DIR = DATA_DIR / "extracted-text"
EXTRACTED_FIGURES_DIR = DATA_DIR / "extracted-figures"
PROCESSED_DIR = DATA_DIR / "processed"
METADATA_DIR = DATA_DIR / "metadata"
MANIFESTS_DIR = DATA_DIR / "manifests"

for _dir in (
    DATA_DIR, RAW_DIR, SYLLABI_DIR, PAPERS_DIR, EXTRACTED_TEXT_DIR,
    EXTRACTED_FIGURES_DIR, PROCESSED_DIR, METADATA_DIR, MANIFESTS_DIR,
):
    _dir.mkdir(parents=True, exist_ok=True)

USER_AGENT = (
    "KTU-SupplyPrep/0.1 (academic dataset ingestion; contact: project maintainer)"
)
REQUEST_TIMEOUT_SECONDS = 60
MIN_REQUEST_INTERVAL_SECONDS = 1.0  # polite rate limit between source requests
