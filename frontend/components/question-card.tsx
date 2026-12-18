"use client";

import { useState } from "react";
import Link from "next/link";
import {
  AlertTriangle, Bookmark, BookmarkCheck, CheckCircle2, ChevronDown, ChevronUp,
  Flag, History, RotateCcw, Sparkles,
} from "lucide-react";
import { api } from "@/lib/api";
import type { AnswerPayload, InlineAnswer, QuestionItem } from "@/lib/types";
import { Badge, Button, Card, Spinner } from "@/components/ui";
import { Markdown } from "@/components/markdown";
import { useAuth } from "@/components/providers";

const statusTone: Record<string, "green" | "amber" | "indigo"> = {
  completed: "green",
  confident: "green",
  needs_revision: "amber",
  studying: "indigo",
};

export function QuestionCard({
  question,
  onChanged,
  compact,
}: {
  question: QuestionItem;
  onChanged?: (q: QuestionItem) => void;
  compact?: boolean;
}) {
  const { user } = useAuth();
  const [item, setItem] = useState(question);
  const [open, setOpen] = useState(false);
  const [answer, setAnswer] = useState<AnswerPayload | InlineAnswer | null>(question.answer ?? null);
  const [answerError, setAnswerError] = useState<string | null>(null);
  const [loadingAnswer, setLoadingAnswer] = useState(false);
  const [busy, setBusy] = useState<string | null>(null);

  const update = (patch: Partial<QuestionItem>) => {
    const next = { ...item, ...patch };
    setItem(next);
    onChanged?.(next);
  };

  const requireAuth = () => {
    if (!user) return false;
    return true;
  };

  const toggleAnswer = async () => {
    if (open) {
      setOpen(false);
      return;
    }
    setOpen(true);
    if (answer || loadingAnswer) return;
    setLoadingAnswer(true);
    setAnswerError(null);
    try {
      const payload = await api<AnswerPayload>(`/api/questions/${item.id}/answer`);
      setAnswer(payload);
    } catch (err) {
      setAnswerError(err instanceof Error && err.message.includes("No answer")
        ? "preparing"
        : err instanceof Error ? err.message : "Failed to load answer");
    } finally {
      setLoadingAnswer(false);
    }
  };

  const setProgress = async (status: string) => {
    if (!requireAuth()) return;
    setBusy("progress");
    try {
      const next = status === item.user_progress ? "not_started" : status;
      await api(`/api/questions/${item.id}/progress`, { method: "PUT", json: { status: next } });
      update({ user_progress: next });
    } finally {
      setBusy(null);
    }
  };

  const toggleBookmark = async () => {
    if (!requireAuth()) return;
    setBusy("bookmark");
    try {
      if (item.bookmarked) {
        await api(`/api/questions/${item.id}/bookmark`, { method: "DELETE" });
      } else {
        await api(`/api/questions/${item.id}/bookmark`, { method: "PUT" });
      }
      update({ bookmarked: !item.bookmarked });
    } finally {
      setBusy(null);
    }
  };

  const addRevision = async () => {
    if (!requireAuth()) return;
    setBusy("revision");
    try {
      await api(`/api/questions/${item.id}/revision`, { method: "POST" });
      update({ revision: { due_at: new Date().toISOString(), status: "active", repetitions: 0 } });
    } finally {
      setBusy(null);
    }
  };

  const reportError = async () => {
    if (!requireAuth()) return;
    const description = window.prompt("What is wrong with this question or answer?");
    if (!description) return;
    await api("/api/error-reports", {
      method: "POST",
      json: { question_id: item.id, description },
    });
    window.alert("Thanks — the error report was submitted for review.");
  };

  const done = item.user_progress === "completed" || item.user_progress === "confident";

  return (
    <Card className="overflow-hidden">
      <div className="p-4 sm:p-5">
        <div className="flex flex-wrap items-center gap-1.5">
          <span className="rounded-md bg-slate-900 px-2 py-0.5 text-xs font-semibold text-white dark:bg-slate-100 dark:text-slate-900">
            Q{item.question_number}{item.subquestion || ""}
          </span>
          <Badge tone="indigo">{item.exam_month} {item.exam_year}</Badge>
          <Badge>{item.exam_type}</Badge>
          {item.marks != null && <Badge tone="amber">{item.marks} marks</Badge>}
          {item.module != null && <Badge>Module {item.module}</Badge>}
          {item.history && item.history.appearances > 1 && (
            <Badge tone="green">
              <History className="h-3 w-3" /> Repeated ×{item.history.appearances}
            </Badge>
          )}
          {item.verification_status === "needs_review" && (
            <Badge tone="rose" className="cursor-help" title={(item.review_flags || []).join(", ")}>
              <AlertTriangle className="h-3 w-3" /> Needs review
            </Badge>
          )}
          {item.user_progress && item.user_progress !== "not_started" && (
            <Badge tone={statusTone[item.user_progress] || "neutral"}>
              {item.user_progress.replace("_", " ")}
            </Badge>
          )}
        </div>

        <p className={`mt-3 whitespace-pre-wrap ${compact ? "text-sm" : "text-[15px]"} leading-7`}>
          {item.question_text}
        </p>

        {item.topic && (
          <p className="mt-2 text-xs text-slate-500">Topic: {item.topic}</p>
        )}

        <div className="mt-4 flex flex-wrap items-center gap-2">
          <Button size="sm" variant="secondary" onClick={() => void toggleAnswer()}>
            <Sparkles className="h-3.5 w-3.5" />
            {open ? "Hide Answer" : "See Answer"}
            {open ? <ChevronUp className="h-3.5 w-3.5" /> : <ChevronDown className="h-3.5 w-3.5" />}
          </Button>
          {user ? (
            <>
              <Button
                size="sm"
                variant={done ? "success" : "outline"}
                loading={busy === "progress"}
                onClick={() => void setProgress("completed")}
              >
                <CheckCircle2 className="h-3.5 w-3.5" /> {done ? "Done" : "Mark as Done"}
              </Button>
              <Button
                size="sm"
                variant={item.bookmarked ? "primary" : "outline"}
                loading={busy === "bookmark"}
                onClick={() => void toggleBookmark()}
              >
                {item.bookmarked ? <BookmarkCheck className="h-3.5 w-3.5" /> : <Bookmark className="h-3.5 w-3.5" />}
                {item.bookmarked ? "Bookmarked" : "Bookmark"}
              </Button>
              <Button size="sm" variant="outline" loading={busy === "revision"} onClick={() => void addRevision()}>
                <RotateCcw className="h-3.5 w-3.5" /> {item.revision ? "In revision" : "Revise"}
              </Button>
              <Button size="sm" variant="ghost" onClick={() => void reportError()}>
                <Flag className="h-3.5 w-3.5" /> Report
              </Button>
            </>
          ) : (
            <Link href="/login" className="text-xs font-medium text-indigo-600 hover:underline">
              Sign in to track progress
            </Link>
          )}
        </div>
      </div>

      {open && (
        <div className="border-t border-slate-100 bg-slate-50/70 p-4 sm:p-5 dark:border-slate-800 dark:bg-slate-950/40">
          {loadingAnswer && (
            <div className="flex items-center gap-2 text-sm text-slate-500">
              <Spinner /> Loading answer…
            </div>
          )}
          {answerError && (
            <div className="flex items-start gap-2 rounded-lg bg-amber-50 p-3 text-sm text-amber-800 dark:bg-amber-950/40 dark:text-amber-200">
              <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0" />
              <div>
                {answerError === "preparing"
                  ? "Answer is currently being prepared."
                  : answerError}
              </div>
            </div>
          )}
          {answer && (
            <div>
              <div className="mb-2 flex flex-wrap items-center gap-2">
                <Badge tone="indigo">AI-assisted</Badge>
                <Badge tone={answer.quality_status === "human_reviewed" ? "green" : "amber"}>
                  {answer.quality_status.replace(/_/g, " ")}
                </Badge>
                <span className="text-[11px] text-slate-500">
                  {answer.provider}{answer.model ? ` · ${answer.model}` : ""}
                </span>
              </div>
              <Markdown>{answer.content_md}</Markdown>
              <p className="mt-3 border-t border-slate-200 pt-2 text-[11px] text-slate-500 dark:border-slate-800">
                {answer.notice}
              </p>
            </div>
          )}
        </div>
      )}
    </Card>
  );
}
