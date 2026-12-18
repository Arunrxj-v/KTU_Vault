"""Provider-independent AI answer engine for KTU examination answers.

Providers:
- OllamaProvider          local models via Ollama (no per-token cost)
- OpenAICompatibleProvider any OpenAI-compatible endpoint
- NoProvider              used when nothing is configured; callers must flag, not invent

The engine never marks generated content as official. Every result carries provider,
model and prompt version so answers can be traced and regenerated.
"""

from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from typing import Protocol

PROMPT_VERSION = "ktu-answer-v1"

MARKS_GUIDANCE = {
    2: "Give a direct definition and the essential points only.",
    3: "Give a clear definition, a short explanation and 2-3 key points.",
    5: "Give a structured explanation with key concepts, an example and any necessary equation or diagram.",
    9: "Give a detailed answer with headings, step-by-step explanation, a worked example and a diagram where relevant.",
    14: "Give a full exam answer: headings, detailed explanation, derivation or algorithm where relevant, a worked example, diagram, and advantages/limitations if applicable.",
}


@dataclass
class GenerationResult:
    text: str
    provider: str
    model: str
    latency_ms: int
    prompt_version: str = PROMPT_VERSION
    raw: dict = field(default_factory=dict)


class Provider(Protocol):
    name: str

    def generate(self, system: str, prompt: str, *, model: str,
                 temperature: float = 0.2, max_tokens: int = 900) -> str: ...


class ProviderUnavailable(RuntimeError):
    pass


class OllamaProvider:
    name = "ollama"

    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    def generate(self, system: str, prompt: str, *, model: str,
                 temperature: float = 0.2, max_tokens: int = 900) -> str:
        payload = {
            "model": model,
            "system": system,
            "prompt": prompt,
            "stream": False,
            "think": False,
            "options": {"temperature": temperature, "num_predict": max_tokens},
        }
        req = urllib.request.Request(
            f"{self.base_url}/api/generate",
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=300) as response:
                data = json.loads(response.read())
        except (urllib.error.URLError, TimeoutError) as exc:
            raise ProviderUnavailable(f"Ollama unavailable: {exc}") from exc
        return (data.get("response") or "").strip()


class OpenAICompatibleProvider:
    name = "openai_compatible"

    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key

    def generate(self, system: str, prompt: str, *, model: str,
                 temperature: float = 0.2, max_tokens: int = 900) -> str:
        if not self.api_key:
            raise ProviderUnavailable("Missing AI_API_KEY")
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": prompt},
            ],
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        req = urllib.request.Request(
            f"{self.base_url}/chat/completions",
            data=json.dumps(payload).encode(),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=300) as response:
                data = json.loads(response.read())
        except (urllib.error.URLError, TimeoutError) as exc:
            raise ProviderUnavailable(f"AI endpoint unavailable: {exc}") from exc
        choices = data.get("choices") or []
        return choices[0]["message"]["content"].strip() if choices else ""


def provider_from_settings(settings) -> Provider | None:
    if settings.ai_provider == "ollama":
        return OllamaProvider(settings.ai_base_url)
    if settings.ai_provider == "openai_compatible":
        return OpenAICompatibleProvider(settings.ai_base_url, settings.ai_api_key)
    return None


def marks_guidance(marks: int | None) -> str:
    if marks is None:
        return ("Marks are unreadable for this question. Write a complete university-exam "
                "answer of roughly 150-300 words with a clear structure.")
    closest = min(MARKS_GUIDANCE, key=lambda m: abs(m - marks))
    return MARKS_GUIDANCE[closest]


SYSTEM_PROMPT = (
    "You are a senior KTU (APJ Abdul Kalam Technological University) B.Tech faculty member "
    "writing model answers for students preparing for supplementary examinations. "
    "Write exactly what a well-prepared student should write in a KTU answer script: "
    "accurate, concise, structured, and exam-oriented. Use Markdown headings and lists. "
    "Use LaTeX ($...$ or $$...$$) for equations and Mermaid code blocks for diagrams when a "
    "diagram is genuinely required. Never invent citations, never claim an answer is official, "
    "and if the question is ambiguous state your interpretation in one line. "
    "You may reason privately, but the final answer MUST be enclosed in "
    "<answer>...</answer> tags and contain only the answer itself."
)

ANSWER_TAG = re.compile(r"<answer>(.*?)</answer>", re.S | re.I)


def extract_final_answer(raw: str) -> tuple[str, bool]:
    """Separate the final answer from any model reasoning.

    Returns (answer_text, had_explicit_tags).
    """
    matches = ANSWER_TAG.findall(raw)
    if matches:
        return matches[-1].strip(), True
    return raw.strip(), False


def build_prompt(*, subject_name: str, subject_code: str, module_title: str | None,
                 module_syllabus: str | None, question_text: str,
                 marks: int | None, question_type: str | None,
                 related_questions: list[str] | None = None) -> str:
    related = ""
    if related_questions:
        related = "\nRelated questions previously asked on this topic:\n" + "\n".join(
            f"- {q}" for q in related_questions[:4]
        )
    return f"""Subject: {subject_name} ({subject_code})
Module: {module_title or 'unspecified'}
Syllabus context for this module:
{(module_syllabus or 'No syllabus excerpt available.')[:2500]}

Question ({marks if marks is not None else 'unknown'} marks, {question_type or 'theory'}):
{question_text}
{related}

Requirements:
1. {marks_guidance(marks)}
2. Structure with headings matching the answer depth.
3. If the question is numerical: show Given data, Formula, Substitution, step-by-step calculation, units and the final answer.
4. If code is required: give a correct algorithm, code, explanation and complexity.
5. If a diagram is essential: include a Mermaid diagram or a clearly described labelled figure.
6. Stay inside the official syllabus context above. Do not pad with unrelated facts.
"""


def validate_answer(text: str, marks: int | None) -> list[str]:
    issues: list[str] = []
    if not text or len(text.strip()) < 40:
        return ["answer_too_short"]
    words = len(text.split())
    min_words = 40 if marks is None else max(30, marks * 12)
    if words < min_words:
        issues.append(f"answer_too_brief_for_marks({words}<{min_words})")
    lowered = text.lower()
    for marker in ("i cannot", "as an ai", "lorem ipsum", "[insert", "todo"):
        if marker in lowered:
            issues.append(f"contains_marker:{marker}")
    if (marks or 0) >= 5 and not any(token in text for token in ("#", "- ", "1.", "•")):
        issues.append("no_structure_for_long_answer")
    if len(text.split()) > 400 + (marks or 5) * 120:
        issues.append("answer_unusually_long")
    return issues


def generate_answer(provider: Provider, *, model: str, subject_name: str,
                    subject_code: str, module_title: str | None,
                    module_syllabus: str | None, question_text: str,
                    marks: int | None, question_type: str | None,
                    related_questions: list[str] | None = None,
                    max_tokens: int = 900) -> GenerationResult:
    prompt = build_prompt(
        subject_name=subject_name, subject_code=subject_code,
        module_title=module_title, module_syllabus=module_syllabus,
        question_text=question_text, marks=marks, question_type=question_type,
        related_questions=related_questions,
    )
    started = time.monotonic()
    raw = provider.generate(SYSTEM_PROMPT, prompt, model=model, max_tokens=max_tokens)
    text, tagged = extract_final_answer(raw)
    return GenerationResult(
        text=text.strip(),
        provider=provider.name,
        model=model,
        latency_ms=int((time.monotonic() - started) * 1000),
        raw={"had_answer_tags": tagged, "raw_chars": len(raw)},
    )
