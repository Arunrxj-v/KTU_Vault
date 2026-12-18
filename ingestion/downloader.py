"""Polite document downloader with checksum deduplication and a dataset manifest."""

import hashlib
import json
import time
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import unquote, urlparse

import httpx

from ingestion.config import (
    MANIFESTS_DIR,
    METADATA_DIR,
    MIN_REQUEST_INTERVAL_SECONDS,
    RAW_DIR,
    USER_AGENT,
)

_last_request_at = 0.0


def _throttle() -> None:
    global _last_request_at
    elapsed = time.monotonic() - _last_request_at
    if elapsed < MIN_REQUEST_INTERVAL_SECONDS:
        time.sleep(MIN_REQUEST_INTERVAL_SECONDS - elapsed)
    _last_request_at = time.monotonic()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def manifest_path() -> Path:
    return MANIFESTS_DIR / "dataset-manifest.json"


def load_manifest() -> dict:
    path = manifest_path()
    if path.exists():
        return json.loads(path.read_text())
    return {"generated_at": None, "documents": []}


def save_manifest(manifest: dict) -> None:
    manifest["generated_at"] = datetime.now(UTC).isoformat()
    manifest_path().write_text(json.dumps(manifest, indent=2, default=str))


@dataclass
class DownloadedDocument:
    url: str
    source_organization: str
    file_path: str
    checksum_sha256: str
    size_bytes: int
    mime_type: str
    downloaded_at: str
    scheme: str | None = None
    subject_code: str | None = None
    subject_name: str | None = None
    exam_year: int | None = None
    exam_month: str | None = None
    exam_type: str | None = None
    document_type: str = "question_paper"
    branch_applicability: list[str] | None = None
    redistribution_status: str = "unknown"
    verification_status: str = "pending"
    duplicate_of: str | None = None
    notes: str = ""


def download(
    url: str,
    *,
    source_organization: str,
    destination: Path,
    scheme: str | None = None,
    subject_code: str | None = None,
    subject_name: str | None = None,
    exam_year: int | None = None,
    exam_month: str | None = None,
    exam_type: str | None = None,
    document_type: str = "question_paper",
    branch_applicability: list[str] | None = None,
    redistribution_status: str = "unknown",
    client: httpx.Client | None = None,
    notes: str = "",
) -> DownloadedDocument:
    destination.parent.mkdir(parents=True, exist_ok=True)
    _throttle()
    own_client = client is None
    client = client or httpx.Client(
        follow_redirects=True, timeout=60,
        headers={"User-Agent": USER_AGENT},
    )
    try:
        response = client.get(url)
        response.raise_for_status()
        content = response.content
    finally:
        if own_client:
            client.close()

    if not destination.exists():
        destination.write_bytes(content)
    checksum = hashlib.sha256(content).hexdigest()
    existing_checksum = sha256_file(destination)

    manifest = load_manifest()
    duplicate_of = next(
        (d["file_path"] for d in manifest["documents"]
         if d["checksum_sha256"] == checksum and d["file_path"] != str(destination)),
        None,
    )
    if existing_checksum != checksum and not duplicate_of:
        # same path, different content: keep the old file under a checksum name
        backup = destination.with_name(
            f"{destination.stem}-{existing_checksum[:12]}{destination.suffix}"
        )
        destination.rename(backup)
        destination.write_bytes(content)

    doc = DownloadedDocument(
        url=url,
        source_organization=source_organization,
        file_path=str(destination),
        checksum_sha256=checksum,
        size_bytes=len(content),
        mime_type=response.headers.get("content-type", "application/octet-stream"),
        downloaded_at=datetime.now(UTC).isoformat(),
        scheme=scheme,
        subject_code=subject_code,
        subject_name=subject_name,
        exam_year=exam_year,
        exam_month=exam_month,
        exam_type=exam_type,
        document_type=document_type,
        branch_applicability=branch_applicability,
        redistribution_status=redistribution_status,
        duplicate_of=duplicate_of,
        notes=notes,
    )
    manifest["documents"] = [
        d for d in manifest["documents"] if d["checksum_sha256"] != checksum
    ] + [asdict(doc)]
    save_manifest(manifest)
    (METADATA_DIR / f"{checksum[:16]}.json").write_text(
        json.dumps(asdict(doc), indent=2)
    )
    return doc


def raw_destination(scheme: str, branch: str, semester: int, subject_code: str,
                    filename: str) -> Path:
    return (RAW_DIR / scheme / branch.lower() / f"s{semester}" / subject_code.lower()
            / filename)


def filename_from_url(url: str) -> str:
    return Path(unquote(urlparse(url).path)).name or "document.pdf"
