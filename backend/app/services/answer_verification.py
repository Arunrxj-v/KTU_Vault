"""Pure, deterministic structural checks for generated answers (Phase 2.1).

This module NEVER calls an LLM, NEVER writes to the database, and NEVER claims
technical correctness or agreement with an official KTU answer key.  It only
looks for obvious structural defects:

* empty / placeholder content,
* answers too short for the question's marks,
* unbalanced Markdown code fences or LaTeX math delimiters,
* obvious topic mismatch via low topic-word overlap with the question.

``human_verified`` is reserved for an explicit admin action; automatic checks
can only produce ``auto_checked`` or ``needs_review``.
"""

from __future__ import annotations

import re
from typing import Any

VERIFICATION_STATUSES = (
    "ai_generated_unverified",
    "auto_checked",
    "needs_review",
    "human_verified",
)
AUTOMATIC_STATUSES = frozenset({"auto_checked", "needs_review"})

DISCLAIMER = (
    "Automatic structural check only. Does not verify technical correctness, "
    "completeness against the syllabus, or agreement with an official KTU answer key."
)

_STOPWORDS = frozenset({
    "a", "an", "and", "any", "are", "as", "at", "be", "by", "can", "do", "does",
    "each", "for", "from", "given", "had", "has", "have", "how", "in", "into",
    "is", "it", "its", "list", "may", "must", "of", "on", "or", "our", "show",
    "state", "that", "the", "their", "them", "then", "there", "these", "they",
    "this", "to", "was", "were", "what", "when", "where", "which", "who", "why",
    "will", "with", "would", "your", "about", "between", "using", "use", "used",
    "compare", "define", "describe", "discuss", "draw", "explain", "find",
    "identify", "illustrate", "justify", "name", "outline", "prove", "write",
    "briefly", "detail", "details", "diagram", "example", "examples", "following",
    "part", "question", "short", "long", "answer", "marks", "module", "scheme",
})

_PLACEHOLDER_EXACT = frozenset({
    "", "-", "--", "---", "—", "...", "?", "n/a", "na", "none", "null", "nil",
    "tbd", "todo", "placeholder", "coming soon", "not available", "unavailable",
    "no answer", "not generated", "answer not generated", "answer not available",
    "not answered", "to be added", "to be written", "to be updated", "under review",
    "pending", "lorem ipsum", "insert answer here",
})

_PLACEHOLDER_SHORT_RE = re.compile(
    r"^(?:no|not|tbd|todo|n/?a|pending|placeholder|coming\s+soon|"
    r"answer\s+(?:not|pending|to\s+be)|to\s+be\s+(?:added|written|updated))\b",
    re.IGNORECASE,
)

_TOKEN_RE = re.compile(r"[a-z0-9]{3,}")
_WORD_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_'-]*")


def _tokens(text: str) -> list[str]:
    """Meaningful lowercase topic tokens (length >= 3, stopwords removed)."""
    return [
        tok for tok in _TOKEN_RE.findall(text.lower())
        if tok not in _STOPWORDS
    ]


def _context_text(syllabus_context: Any) -> str:
    """Normalize optional syllabus context (str, list, tuple or dict) to text."""
    if syllabus_context is None:
        return ""
    if isinstance(syllabus_context, str):
        return syllabus_context
    if isinstance(syllabus_context, dict):
        return " ".join(str(v) for v in syllabus_context.values() if v is not None)
    if isinstance(syllabus_context, (list, tuple, set)):
        return " ".join(str(v) for v in syllabus_context if v is not None)
    return str(syllabus_context)


def _check_non_empty(answer_text: str) -> dict[str, str]:
    stripped = answer_text.strip()
    lowered = stripped.lower()
    is_placeholder = lowered in _PLACEHOLDER_EXACT or (
        len(stripped) < 60 and len(_WORD_RE.findall(stripped)) <= 8
        and bool(_PLACEHOLDER_SHORT_RE.match(lowered))
    )
    if is_placeholder:
        return {
            "name": "non_empty",
            "result": "fail",
            "detail": "Answer is empty or a placeholder; no answer content detected.",
        }
    return {"name": "non_empty", "result": "pass", "detail": "Answer has non-placeholder text."}


def _check_length_for_marks(answer_text: str, marks: int | float | None) -> dict[str, str]:
    try:
        marks_value = int(marks) if marks is not None else None
    except (TypeError, ValueError):
        marks_value = None
    if marks_value is not None and marks_value > 0:
        min_words = max(12, marks_value * 6)
    else:
        min_words = 12
    word_count = len(_WORD_RE.findall(answer_text))
    if word_count < min_words * 0.6:
        result = "fail"
    elif word_count < min_words:
        result = "warn"
    else:
        result = "pass"
    return {
        "name": "length_for_marks",
        "result": result,
        "detail": (
            f"Found {word_count} words for {marks_value if marks_value else 'unknown'} marks "
            f"(structural minimum {min_words} words)."
        ),
    }


def _check_delimiters(answer_text: str) -> dict[str, str]:
    problems: list[str] = []
    fences = answer_text.count("```")
    if fences % 2 != 0:
        problems.append("odd number of Markdown code fences (```)")
    # An odd number of '$$' markers is itself unbalanced; strip complete pairs
    # first so their '$' characters are not counted as inline math.
    display_dollars = answer_text.count("$$")
    if display_dollars % 2 != 0:
        problems.append("unbalanced '$$' display math delimiters")
    without_display_math = answer_text.replace("$$", "")
    inline_dollars = len(re.findall(r"(?<!\\)\$", without_display_math))
    if inline_dollars % 2 != 0:
        problems.append("unbalanced '$' math delimiters")
    if len(re.findall(r"(?<!\\)\\\(", answer_text)) != len(re.findall(r"(?<!\\)\\\)", answer_text)):
        problems.append("unbalanced '\\(' / '\\)' math delimiters")
    if len(re.findall(r"(?<!\\)\\\[", answer_text)) != len(re.findall(r"(?<!\\)\\\]", answer_text)):
        problems.append("unbalanced '\\[' / '\\]' math delimiters")
    if problems:
        return {
            "name": "delimiters_balanced",
            "result": "fail",
            "detail": "Unbalanced formatting: " + "; ".join(problems) + ".",
        }
    return {
        "name": "delimiters_balanced",
        "result": "pass",
        "detail": "Code fences and math delimiters are balanced.",
    }


def _check_topic_overlap(
    question_text: str, answer_text: str, syllabus_context: Any
) -> dict[str, str]:
    question_terms = list(dict.fromkeys(_tokens(question_text)))
    context = _context_text(syllabus_context)
    if context and len(question_terms) < 3:
        extra = [t for t in dict.fromkeys(_tokens(context)) if t not in question_terms]
        question_terms = (question_terms + extra[:8])[:12]
    if not question_terms:
        return {
            "name": "topic_overlap",
            "result": "warn",
            "detail": "Question has too few topic words to assess overlap.",
        }
    answer_terms = set(_tokens(answer_text))
    overlap = len(set(question_terms) & answer_terms) / len(question_terms)
    if overlap < 0.1:
        result = "fail"
        detail = (
            f"Low topic-word overlap ({overlap:.0%}) with the question; "
            "possible mismatched answer."
        )
    elif overlap < 0.25:
        result = "warn"
        detail = f"Limited topic-word overlap ({overlap:.0%}) with the question."
    else:
        result = "pass"
        detail = f"Topic-word overlap ({overlap:.0%}) is consistent with the question."
    return {
        "name": "topic_overlap",
        "result": result,
        "detail": detail,
        "overlap": round(overlap, 3),
    }


def evaluate_answer(
    question_text: str | None,
    answer_md: str | None,
    marks: int | float | None = None,
    syllabus_context: str | list[str] | dict | None = None,
) -> dict[str, Any]:
    """Run pure structural checks on a stored answer.

    Returns a structured dictionary with ``status`` (one of
    ``VERIFICATION_STATUSES``), ``checks`` (each with ``name``, ``result`` in
    ``pass``/``fail``/``warn`` and ``detail``), ``reasons``, and an explicit
    ``human_verified: False`` flag.  Automatic evaluation can only yield
    ``auto_checked`` or ``needs_review`` — never ``human_verified``.
    """
    q_text = question_text or ""
    a_text = answer_md or ""
    checks = [
        _check_non_empty(a_text),
        _check_length_for_marks(a_text, marks),
        _check_delimiters(a_text),
        _check_topic_overlap(q_text, a_text, syllabus_context),
    ]
    has_problem = any(c["result"] != "pass" for c in checks)
    status = "needs_review" if has_problem else "auto_checked"
    reasons = [
        f"{c['name']} ({c['result']}): {c['detail']}"
        for c in checks if c["result"] != "pass"
    ]
    if not reasons:
        reasons.append("No structural issues detected; " + DISCLAIMER[0].lower() + DISCLAIMER[1:])
    result = {
        "status": status,
        "checks": checks,
        "reasons": reasons,
        "human_verified": False,
        "automatic_only": True,
        "disclaimer": DISCLAIMER,
    }
    # Defensive invariant: automatic checks can never assert human verification.
    assert result["status"] in AUTOMATIC_STATUSES and result["human_verified"] is False
    return result
