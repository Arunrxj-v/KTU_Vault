#!/usr/bin/env python3
"""CLI for the resumable video quality pipeline."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT, ROOT / "backend"):
    if str(_p) not in sys.path: sys.path.insert(0, str(_p))
from audit.quality_pipeline import QualityPipeline  # noqa: E402
from audit.video_quality_worker import RateLimited  # noqa: E402

def _common(parser, suppress=False):
    default = argparse.SUPPRESS if suppress else None
    parser.add_argument("--run-dir", default="audit/video-quality-run" if not suppress else default)
    parser.add_argument("--max-height", type=int, default=720 if not suppress else default)
    parser.add_argument("--daily-api-units", type=int, default=8000 if not suppress else default)

def build_parser():
    parser = argparse.ArgumentParser(description="KTU Vault resumable video quality pipeline")
    _common(parser)
    subs = parser.add_subparsers(dest="command", required=True)
    p = subs.add_parser("analyze"); _common(p, True)
    p.add_argument("--video-id", required=True); p.add_argument("--question-id", type=int, required=True)
    p.add_argument("--media-file"); p.add_argument("--skip-review", action="store_true", default=argparse.SUPPRESS)
    p = subs.add_parser("replace"); _common(p, True)
    p.add_argument("--question-id", type=int, required=True); p.add_argument("--max-queries", type=int, default=2)
    p.add_argument("--max-candidates", type=int, default=4)
    p.add_argument("--cached-only", action="store_true", default=False)
    p = subs.add_parser("batch"); _common(p, True)
    p.add_argument("--limit", type=int, default=10); p.add_argument("--priority", choices=["reported", "popular", "all"], default="reported")
    p = subs.add_parser("batch-mappings"); _common(p, True)
    p.add_argument("--limit", type=int, default=10); p.add_argument("--priority", choices=["reported", "popular", "all"], default="reported")
    p = subs.add_parser("status"); _common(p, True)
    for sub in subs.choices.values():
        sub.add_argument("--skip-sync", action="store_true", dest="skip_sync", default=argparse.SUPPRESS)
    return parser

def main(argv=None):
    args = build_parser().parse_args(argv)
    pipe = None
    try:
        pipe = QualityPipeline(getattr(args, "run_dir", "audit/video-quality-run"), max_height=getattr(args, "max_height", 720), daily_api_units=getattr(args, "daily_api_units", 8000))
        if not getattr(args, "skip_sync", False):
            pipe.sync()
        if args.command == "analyze":
            question = pipe._get_question(args.question_id)
            if not question: raise ValueError(f"question {args.question_id} not found")
            result = pipe.analyze_video(args.video_id, question, media_file=args.media_file, skip_review=getattr(args, "skip_review", False))
        elif args.command == "replace":
            result = pipe.replace(args.question_id, max_queries=args.max_queries, max_candidates=args.max_candidates,
                                  cached_only=getattr(args, "cached_only", False))
        elif args.command == "batch":
            result = pipe.batch(limit=args.limit, priority=args.priority)
        elif args.command == "batch-mappings":
            result = pipe.batch_mappings(limit=args.limit, priority=args.priority)
        else:
            result = pipe.status()
        print(json.dumps(result, indent=2, default=str))
        return 0
    except RateLimited as exc:
        print(json.dumps({"error": str(exc), "status": "rate_limited"}, indent=2, default=str))
        return 1
    except Exception as exc:
        print(json.dumps({"error": str(exc), "status": "error"}, indent=2, default=str))
        return 1
    finally:
        if pipe is not None: pipe.close()

if __name__ == "__main__":
    raise SystemExit(main())
