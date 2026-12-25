#!/usr/bin/env python3
"""Reversible split of seven collapsed rows (QA fix batch 167).

- 26563 / answer 23698 (MET206 paper 1635 p1): row numbered 11 merges printed
  11 b), 12 a).
- 26565 / answer 23700 (MET206 paper 1635 p2): row numbered 13 merges printed
  13 a), 13 b), 14 a), 14 b).
- 26570 / answer 23705 (MET206 paper 1635 p2): row numbered 17 merges printed
  17 b), 18 a), 18 b).
- 26578 / answer 11184 (EC365 paper 1636 p1): row numbered 5 merges printed
  4 a), 4 b), 5 a), 5 b), 6 a).
- 26579 / answer 11185 (EC365 paper 1636 p1): row numbered 5 merges printed
  6 b), 7 a).
- 26580 / answer 11186 (EC365 paper 1636 p1-2): row numbered 5 merges printed
  7 b), 8 a), 8 b), 9 a), 9 b).
- 26593 / answer 24335 (MET372 paper 1637 p1): row numbered 13 merges printed
  13 a), 13 b), 14 a), 14 b).

Each combined answer is split at its section headings and the combined original
is preserved as answer_versions v1. New rows keep the printed numbers and marks.

Backup JSON is written next to this script before any SQL is applied.
Rollback: restore the seven original question rows and answers from the backup
JSON, delete the created question rows (their answers cascade), and delete the
answer_versions rows.
"""
import json
import subprocess
import sys

PROJECT = "/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep"
sys.path.insert(0, PROJECT)

from ingestion.paper_loader import question_hash  # noqa: E402

CONT = "ktu-supplyprep-db-1"
BACKUP_JSON = f"{PROJECT}/documentation/agents/qa-fix-backups/2026-12-23-batch167-splits.json"

SPECS = [
    {
        "qid": 26563, "ans": 23698,
        "keep": {"text": "A nozzle of 50 mm diameter delivers a stream of water at 20 m/s perpendicular to a plate that moves away from the jet at 5 m/s Find (1) The force on the plate (2) the work done (3) the efficiency of the plate",
                 "num": "11", "sub": "b", "marks": 7},
        "parts": [
            {"marker": "## Part (b) – Francis turbine: construction and working", "num": "12", "sub": "a", "marks": 7,
             "text": "Describe the construction and working of a Francis turbine with neat labeled diagrams."},
        ],
    },
    {
        "qid": 26565, "ans": 23700,
        "keep": {"text": "Derive the theory of draft tubes, types of draft tubes, and explain how draft tubes improve turbine performance.",
                 "num": "13", "sub": "a", "marks": 7},
        "parts": [
            {"marker": "## 2. Inward radial flow reaction turbine – efficiency and degree of reaction", "num": "13", "sub": "b", "marks": 7,
             "text": "Derive the expression for efficiency and degree of reaction of an inward radial flow turbine"},
            {"marker": "## 3. Centrifugal pump – velocity triangles and work done", "num": "14", "sub": "a", "marks": 7,
             "text": "Draw and explain inlet and outlet velocity triangles of a centrifugal pump and derive work done."},
            {"marker": "## 4. Kaplan turbine – construction and working", "num": "14", "sub": "b", "marks": 7,
             "text": "Describe the construction and working of a Kaplan turbine with neat sketch."},
        ],
    },
    {
        "qid": 26570, "ans": 23705,
        "keep": {"text": "Explain the classification of compressors. With a neat sketch, describe the working of a single-stage reciprocating air compressor.",
                 "num": "17", "sub": "b", "marks": 7},
        "parts": [
            {"marker": "## Rotary compressors", "num": "18", "sub": "a", "marks": 7,
             "text": "Explain the working of a Roots blower, vane compressor, and screw compressor"},
            {"marker": "## Work done without clearance volume", "num": "18", "sub": "b", "marks": 7,
             "text": "Derive the expression for work done during compression (a) without clearance volume and (b) with clearance volume."},
        ],
    },
    {
        "qid": 26578, "ans": 11184,
        "keep": {"text": "What is oximetry? Explain the working of an oximeter with a diagram.",
                 "num": "4", "sub": "a", "marks": 8},
        "parts": [
            {"marker": "## EEG electrode placement - 10-20 system", "num": "4", "sub": "b", "marks": 7,
             "text": "Explain the 10-20 system for EEG electrodes?"},
            {"marker": "## Nerve conduction velocity (NCV)", "num": "5", "sub": "a", "marks": 7,
             "text": "Define nerve conduction velocity and describe its significance in EMG measurements."},
            {"marker": "## Diathermy (surgical)", "num": "5", "sub": "b", "marks": 8,
             "text": "What is diathermy? With a neat block diagram, explain the working of surgical diathermy."},
            {"marker": "## Dialysers", "num": "6", "sub": "a", "marks": 10,
             "text": "With a suitable block diagram, explain the working of dialyzers. State the applications of dialyzers."},
        ],
    },
    {
        "qid": 26579, "ans": 11185,
        "keep": {"text": "Explain the working principle of cardiac defibrillator.",
                 "num": "6", "sub": "b", "marks": 5},
        "parts": [
            {"marker": "## Image reconstruction process in CT", "num": "7", "sub": "a", "marks": 10,
             "text": "Explain the image reconstruction process in computed tomography (CT). State the advantages of CT over X-ray imaging."},
        ],
    },
    {
        "qid": 26580, "ans": 11186,
        "keep": {"text": "Explain the pulse-echo system in ultrasonic imaging. List the applications of ultrasonic imaging",
                 "num": "7", "sub": "b", "marks": 10},
        "parts": [
            {"marker": "## X-ray machine - working and applications", "num": "8", "sub": "a", "marks": 10,
             "text": "Describe the working of X-ray machine. List the applications of X-ray imaging in medicine."},
            {"marker": "## Components of a biotelemetry system", "num": "8", "sub": "b", "marks": 10,
             "text": "Explain the components of a biotelemetry system. List any three applications of telemetry in medicine."},
            {"marker": "## Most suited technique for analysing the human brain", "num": "9", "sub": "a", "marks": 10,
             "text": "Suggest the most suited medical imaging technique for analysing human brain. Explain its working principle."},
            {"marker": "## Electric shock hazard and safety codes", "num": "9", "sub": "b", "marks": 10,
             "text": "Define electric shock hazard. List the safety codes for electro medical equipment."},
        ],
    },
    {
        "qid": 26593, "ans": 24335,
        "keep": {"text": "Explain the principle of diffusion welding",
                 "num": "13", "sub": "a", "marks": 8},
        "parts": [
            {"marker": "## Steps in adhesive bonding", "num": "13", "sub": "b", "marks": 6,
             "text": "List the different steps in adhesive bonding"},
            {"marker": "## Types of adhesives and bonding methods", "num": "14", "sub": "a", "marks": 10,
             "text": "Explain the types of adhesives and bonding method used in adhesive welding"},
            {"marker": "## Four applications of cold pressure welding", "num": "14", "sub": "b", "marks": 4,
             "text": "Write four application of cold pressure welding"},
        ],
    },
]


def psql(sql: str, tuples_only=True) -> str:
    cmd = ["podman", "exec", "-i", CONT, "psql", "-U", "supplyprep", "-d", "supplyprep",
           "-v", "ON_ERROR_STOP=1", "-X", "-q"]
    if tuples_only:
        cmd += ["-t", "-A"]
    p = subprocess.run(cmd, input=sql, capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(f"psql failed:\n{p.stderr}\nSQL:\n{sql[:3000]}")
    return p.stdout


def q(text):
    return "$q$" + text + "$q$"


def fetch(qid):
    sql = (
        "SELECT json_agg(row_to_json(t)) FROM ("
        "SELECT q.id, q.paper_id, q.section, q.question_number, q.subquestion, q.choice_group,"
        " q.question_text, q.marks, q.module_number, q.topic, q.question_type, q.has_figure,"
        " q.source_page, q.verification_status, q.review_flags, q.question_hash,"
        " q.semantic_cluster_id, q.created_at,"
        " a.id AS answer_id, a.content_md, a.provider, a.model, a.prompt_version,"
        " a.quality_status, a.review_status, a.references, a.generation_ms, a.generated_at"
        " FROM questions q LEFT JOIN answers a ON a.question_id = q.id"
        f" WHERE q.id = {qid} ORDER BY a.id) t;"
    )
    out = psql(sql).strip()
    return json.loads(out) if out else []


def line_offset(text, marker):
    """Offset of the line that exactly equals marker (ignoring trailing blanks)."""
    pos = 0
    for line in text.splitlines(keepends=True):
        if line.strip() == marker:
            return pos
        pos += len(line)
    raise SystemExit(f"marker line not found: {marker!r}")


backup = {"batch": 167, "date": "2026-12-23", "splits": []}
sql_parts = ["BEGIN;"]
for spec in SPECS:
    rows = fetch(spec["qid"])
    if len(rows) != 1 or rows[0]["answer_id"] != spec["ans"]:
        raise SystemExit(f"unexpected rows for {spec['qid']}: {rows}")
    r = rows[0]
    ans = r["content_md"] or ""
    if psql(f"SELECT count(*) FROM answer_versions WHERE answer_id = {spec['ans']};").strip() != "0":
        raise SystemExit(f"answer {spec['ans']} already has versions")

    offsets = []
    for sp in spec["parts"]:
        markers = sp.get("markers") or [sp["marker"]]
        offs = [line_offset(ans, m) for m in markers]
        offsets.append(min(offs))
    if offsets != sorted(offsets) or len(set(offsets)) != len(offsets) or offsets[0] == 0:
        raise SystemExit(f"bad marker offsets for {spec['qid']}: {offsets}")

    keep_start = 0
    if spec.get("strip_preamble"):
        first_nl = ans.find("\n\n")
        if first_nl < 0 or first_nl > offsets[0]:
            raise SystemExit(f"no preamble found for {spec['qid']}")
        keep_start = first_nl + 2
    keep_part = ans[keep_start:offsets[0]].rstrip()

    parts = []
    for n, sp in enumerate(spec["parts"]):
        end = offsets[n + 1] if n + 1 < len(spec["parts"]) else len(ans)
        parts.append(ans[offsets[n]:end].strip() + "\n")

    backup["splits"].append({"question": r, "keep": spec["keep"], "keep_part": keep_part,
                             "parts": [{"meta": {k: v for k, v in p.items() if k != "markers"},
                                        "content": c} for p, c in zip(spec["parts"], parts)]})

    sql_parts.append(f"-- {spec['qid']}")
    sql_parts.append(
        f"UPDATE questions SET question_text = {q(spec['keep']['text'])},"
        f" marks = {spec['keep']['marks']}, question_number = {q(spec['keep']['num'])},"
        f" subquestion = {q(spec['keep']['sub'])},"
        f" question_hash = {q(question_hash(spec['keep']['text']))} WHERE id = {spec['qid']};")
    sql_parts.append(
        "INSERT INTO answer_versions (answer_id, version, content_md, change_note, created_at)"
        f" SELECT {spec['ans']}, 1, content_md,"
        f" 'combined merged answer preserved before split of question {spec['qid']}', now()"
        f" FROM answers WHERE id = {spec['ans']};")
    sql_parts.append(f"UPDATE answers SET content_md = {q(keep_part)} WHERE id = {spec['ans']};")
    for sp, part in zip(spec["parts"], parts):
        sql_parts.append(
            "WITH ins AS ("
            "INSERT INTO questions (paper_id, section, question_number, subquestion, choice_group,"
            " question_text, marks, module_number, topic, question_type, has_figure, source_page,"
            " verification_status, question_hash, semantic_cluster_id, created_at)"
            f" SELECT paper_id, section, {q(sp['num'])}, {q(sp['sub'])}, NULL,"
            f" {q(sp['text'])}, {sp['marks']}, module_number, topic, question_type, has_figure,"
            f" source_page, verification_status, {q(question_hash(sp['text']))},"
            f" semantic_cluster_id, now() FROM questions WHERE id = {spec['qid']} RETURNING id)"
            " INSERT INTO answers (question_id, content_md, provider, model, prompt_version,"
            " quality_status, review_status, generated_at)"
            f" SELECT id, {q(part)}, {q(r['provider'])}, {q(r['model'] or '')},"
            f" {q(r['prompt_version'] or 'authored-v1')}, {q(r['quality_status'])},"
            f" {q(r['review_status'])}, now() FROM ins;")
sql_parts.append("COMMIT;")
sql = "\n".join(sql_parts)

open(BACKUP_JSON, "w").write(json.dumps(backup, indent=1, default=str))
open("/tmp/qa-fix-batch167-splits.sql", "w").write(sql)
if "--apply" not in sys.argv:
    print("DRY RUN: backup + SQL written, nothing applied")
    print(sql[:2500])
else:
    psql(sql, tuples_only=False)
    print("OK: batch 167 splits applied")
