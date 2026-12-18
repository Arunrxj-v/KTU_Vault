"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  AlarmClock, CheckCircle2, ChevronLeft, ChevronRight, ClipboardCheck, Flag,
  Play, Send, Sparkles,
} from "lucide-react";
import { api } from "@/lib/api";
import type { AnswerPayload, MockDetail, PredictedPaper } from "@/lib/types";
import { Badge, Button, Card, EmptyState, LoadingBlock, ProgressBar, SectionTitle, cn } from "@/components/ui";
import { Markdown } from "@/components/markdown";

interface MockResult {
  mock_id: number;
  estimated_marks: number;
  max_marks: number;
  is_official: boolean;
  module_performance: Record<string, { scored: number; max: number }>;
  recommendations: string[];
  notice: string;
}

function useCountdown(deadline: number | null) {
  const [remaining, setRemaining] = useState<number | null>(null);
  useEffect(() => {
    if (deadline === null) return;
    const tick = () => setRemaining(Math.max(0, Math.floor((deadline - Date.now()) / 1000)));
    tick();
    const timer = setInterval(tick, 1000);
    return () => clearInterval(timer);
  }, [deadline]);
  return remaining;
}

function formatClock(seconds: number | null) {
  if (seconds === null) return "—";
  const h = Math.floor(seconds / 3600);
  const m = Math.floor((seconds % 3600) / 60);
  const s = seconds % 60;
  return `${h.toString().padStart(2, "0")}:${m.toString().padStart(2, "0")}:${s.toString().padStart(2, "0")}`;
}

export function MockTab({ subjectId }: { subjectId: number }) {
  const [papers, setPapers] = useState<PredictedPaper[] | null>(null);
  const [selectedSet, setSelectedSet] = useState<string>("A");
  const [mock, setMock] = useState<MockDetail | null>(null);
  const [result, setResult] = useState<MockResult | null>(null);
  const [active, setActive] = useState(0);
  const [drafts, setDrafts] = useState<Record<number, string>>({});
  const [reviewFlags, setReviewFlags] = useState<Record<number, boolean>>({});
  const [savedAt, setSavedAt] = useState<Record<number, string>>({});
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [modelAnswer, setModelAnswer] = useState<{ id: number; payload: AnswerPayload | null } | null>(null);
  const storageKey = `supplyprep-mock-${subjectId}`;
  const debounceRef = useRef<Record<number, ReturnType<typeof setTimeout>>>({});

  useEffect(() => {
    api<PredictedPaper[]>(`/api/subjects/${subjectId}/predicted-papers`)
      .then(setPapers).catch(() => setPapers([]));
  }, [subjectId]);

  const loadMock = useCallback(async (mockId: number) => {
    const detail = await api<MockDetail>(`/api/mock-exams/${mockId}`);
    setMock(detail);
    setDrafts(Object.fromEntries(detail.attempts.map((a) => [a.id, a.answer_text || ""])));
    setReviewFlags(Object.fromEntries(detail.attempts.map((a) => [a.id, a.marked_for_review])));
    if (detail.status !== "in_progress") {
      const res = await api<MockResult>(`/api/mock-exams/${mockId}/result`).catch(() => null);
      if (res) setResult(res);
    }
    return detail;
  }, []);

  useEffect(() => {
    const stored = typeof window !== "undefined" ? localStorage.getItem(storageKey) : null;
    if (stored) {
      void loadMock(Number(stored)).catch(() => localStorage.removeItem(storageKey));
    }
  }, [loadMock, storageKey]);

  const deadline = useMemo(() => {
    if (!mock || mock.status !== "in_progress") return null;
    return new Date(mock.started_at).getTime() + mock.time_limit_minutes * 60_000;
  }, [mock]);
  const remaining = useCountdown(deadline);

  const start = async () => {
    const paper = papers?.find((p) => p.set_label === selectedSet) ?? papers?.[0];
    if (!paper) return;
    setBusy(true);
    setError(null);
    try {
      const created = await api<{ id: number }>("/api/mock-exams", {
        method: "POST",
        json: { predicted_paper_id: paper.id, time_limit_minutes: 180 },
      });
      localStorage.setItem(storageKey, String(created.id));
      await loadMock(created.id);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Could not start mock exam");
    } finally {
      setBusy(false);
    }
  };

  const saveAttempt = useCallback(async (attemptId: number, text: string, flag: boolean) => {
    if (!mock || mock.status !== "in_progress") return;
    try {
      await api(`/api/mock-exams/${mock.id}/attempts/${attemptId}`, {
        method: "PUT",
        json: { answer_text: text, marked_for_review: flag },
      });
      setSavedAt((cur) => ({ ...cur, [attemptId]: new Date().toLocaleTimeString() }));
    } catch (e) {
      setError(e instanceof Error ? e.message : "Autosave failed");
    }
  }, [mock]);

  const onDraftChange = (attemptId: number, text: string) => {
    setDrafts((cur) => ({ ...cur, [attemptId]: text }));
    clearTimeout(debounceRef.current[attemptId]);
    debounceRef.current[attemptId] = setTimeout(() => {
      void saveAttempt(attemptId, text, reviewFlags[attemptId] ?? false);
    }, 900);
  };

  const toggleReview = async (attemptId: number) => {
    const next = !(reviewFlags[attemptId] ?? false);
    setReviewFlags((cur) => ({ ...cur, [attemptId]: next }));
    await saveAttempt(attemptId, drafts[attemptId] ?? "", next);
  };

  const submit = async () => {
    if (!mock) return;
    if (!window.confirm("Submit the mock exam? You cannot edit answers afterwards.")) return;
    setBusy(true);
    try {
      const res = await api<MockResult>(`/api/mock-exams/${mock.id}/submit`, { method: "POST" });
      setResult(res);
      setMock((cur) => (cur ? { ...cur, status: "submitted" } : cur));
    } catch (e) {
      setError(e instanceof Error ? e.message : "Submission failed");
    } finally {
      setBusy(false);
    }
  };

  const reset = () => {
    localStorage.removeItem(storageKey);
    setMock(null);
    setResult(null);
    setActive(0);
    setDrafts({});
  };

  const viewModelAnswer = async (questionId: number) => {
    setModelAnswer({ id: questionId, payload: null });
    try {
      const payload = await api<AnswerPayload>(`/api/questions/${questionId}/answer`);
      setModelAnswer({ id: questionId, payload });
    } catch {
      setModelAnswer({ id: questionId, payload: null });
    }
  };

  if (!mock) {
    if (papers === null) return <LoadingBlock label="Loading predicted papers…" />;
    if (papers.length === 0) {
      return <EmptyState icon={<Sparkles className="h-8 w-8" />} title="No predicted paper available"
        description="A mock exam is built from a predicted paper. Generate predicted papers for this subject first." />;
    }
    return (
      <div className="mx-auto max-w-2xl">
        <SectionTitle title="Mock examination" subtitle="Timed, exam-style attempt of a predicted paper" />
        <Card className="p-6">
          <label className="text-xs font-medium uppercase tracking-wide text-slate-400">Choose a paper set</label>
          <div className="mt-2 flex gap-2">
            {papers.map((p) => (
              <button key={p.id} onClick={() => setSelectedSet(p.set_label)}
                className={cn("rounded-lg border px-4 py-2 text-sm font-medium",
                  selectedSet === p.set_label
                    ? "border-indigo-500 bg-indigo-50 text-indigo-700 dark:bg-indigo-950 dark:text-indigo-300"
                    : "border-slate-200 dark:border-slate-700")}>
                Paper {p.set_label}
              </button>
            ))}
          </div>
          <ul className="mt-5 space-y-2 text-sm text-slate-600 dark:text-slate-300">
            <li>• 3-hour timer, auto-saved drafts, question navigation.</li>
            <li>• AI-assisted marks afterwards are unofficial estimates.</li>
            <li>• Model answers and module-wise recommendations are shown on submission.</li>
          </ul>
          {error && <p className="mt-3 text-sm text-rose-600">{error}</p>}
          <Button className="mt-5 w-full" size="lg" loading={busy} onClick={() => void start()}>
            <Play className="h-4 w-4" /> Start mock exam
          </Button>
        </Card>
      </div>
    );
  }

  if (mock.status !== "in_progress" && result) {
    return (
      <div className="mx-auto max-w-3xl space-y-4">
        <Card className="p-6 text-center">
          <CheckCircle2 className="mx-auto h-10 w-10 text-emerald-500" />
          <h2 className="mt-3 text-xl font-bold">Exam submitted</h2>
          <p className="mt-1 text-sm text-slate-500">{result.notice}</p>
          <div className="mx-auto mt-5 grid max-w-md grid-cols-2 gap-3">
            <div className="rounded-xl bg-indigo-50 p-4 dark:bg-indigo-950">
              <p className="text-3xl font-bold text-indigo-700 dark:text-indigo-300">{result.estimated_marks}</p>
              <p className="text-xs text-indigo-600/70 dark:text-indigo-300/70">estimated marks</p>
            </div>
            <div className="rounded-xl bg-slate-100 p-4 dark:bg-slate-800">
              <p className="text-3xl font-bold">{result.max_marks}</p>
              <p className="text-xs text-slate-500">maximum marks</p>
            </div>
          </div>
          <p className="mt-2 text-[11px] text-slate-400">Unofficial · not a KTU evaluation</p>
        </Card>
        {Object.keys(result.module_performance || {}).length > 0 && (
          <Card className="p-5">
            <h3 className="text-sm font-semibold">Module-wise performance</h3>
            <div className="mt-3 space-y-2">
              {Object.entries(result.module_performance).map(([mod, perf]) => (
                <div key={mod}>
                  <div className="flex justify-between text-xs">
                    <span>Module {mod}</span>
                    <span className="text-slate-500">{perf.scored} / {perf.max}</span>
                  </div>
                  <ProgressBar value={perf.max ? (perf.scored / perf.max) * 100 : 0} className="mt-1" />
                </div>
              ))}
            </div>
            {result.recommendations.length > 0 && (
              <div className="mt-4 rounded-lg bg-amber-50 p-3 text-xs text-amber-800 dark:bg-amber-950/30 dark:text-amber-200">
                <p className="font-medium">Recommended revision</p>
                <ul className="mt-1 list-disc pl-4">
                  {result.recommendations.map((r) => <li key={r}>{r}</li>)}
                </ul>
              </div>
            )}
          </Card>
        )}
        <Card className="p-5">
          <h3 className="text-sm font-semibold">Model answers</h3>
          <div className="mt-3 space-y-2">
            {mock.attempts.map((a) => (
              <div key={a.id} className="rounded-lg border border-slate-100 p-3 dark:border-slate-800">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <p className="text-xs font-medium">Q{a.question_number} · {a.marks} marks</p>
                  <div className="flex gap-2">
                    {(a.related_question_ids || []).length > 0 && (
                      <Button size="sm" variant="secondary" onClick={() => void viewModelAnswer((a.related_question_ids || [])[0])}>
                        View model answer
                      </Button>
                    )}
                  </div>
                </div>
                {modelAnswer && modelAnswer.id === (a.related_question_ids || [])[0] && (
                  <div className="mt-2 rounded-lg bg-slate-50 p-3 dark:bg-slate-950">
                    {modelAnswer.payload ? <Markdown>{modelAnswer.payload.content_md}</Markdown>
                      : <p className="text-xs text-slate-500">No answer available for this question yet.</p>}
                  </div>
                )}
              </div>
            ))}
          </div>
        </Card>
        <div className="flex justify-center">
          <Button variant="outline" onClick={reset}>Attempt another mock</Button>
        </div>
      </div>
    );
  }

  const attempt = mock.attempts[active];
  const answered = mock.attempts.filter((a) => (drafts[a.id] || "").trim().length > 0).length;
  return (
    <div className="grid gap-4 lg:grid-cols-[1fr_240px]">
      <div>
        <Card className="flex flex-wrap items-center justify-between gap-3 p-3">
          <div className="flex items-center gap-2 text-sm font-medium">
            <ClipboardCheck className="h-4 w-4 text-indigo-500" /> Paper {mock.set_label} · Mock exam
          </div>
          <div className="flex items-center gap-3">
            <span className={cn("flex items-center gap-1.5 rounded-lg px-2.5 py-1 text-sm font-semibold tabular-nums",
              (remaining ?? 0) < 600 ? "bg-rose-50 text-rose-600 dark:bg-rose-950" : "bg-slate-100 dark:bg-slate-800")}>
              <AlarmClock className="h-4 w-4" /> {formatClock(remaining)}
            </span>
            <Button size="sm" loading={busy} onClick={() => void submit()}>
              <Send className="h-3.5 w-3.5" /> Submit
            </Button>
          </div>
        </Card>
        {attempt && (
          <Card className="mt-3 p-5">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div className="flex flex-wrap items-center gap-1.5">
                <Badge tone="indigo">Q{attempt.question_number}</Badge>
                {attempt.marks != null && <Badge tone="amber">{attempt.marks} marks</Badge>}
                {attempt.section && <Badge>{attempt.section}</Badge>}
                {attempt.module_number != null && <Badge>Module {attempt.module_number}</Badge>}
              </div>
              <Button size="sm" variant={reviewFlags[attempt.id] ? "primary" : "outline"} onClick={() => void toggleReview(attempt.id)}>
                <Flag className="h-3.5 w-3.5" /> {reviewFlags[attempt.id] ? "Marked" : "Mark for review"}
              </Button>
            </div>
            <p className="mt-3 whitespace-pre-wrap text-sm leading-7">{attempt.question_text}</p>
            <textarea
              value={drafts[attempt.id] ?? ""}
              onChange={(e) => onDraftChange(attempt.id, e.target.value)}
              onBlur={() => void saveAttempt(attempt.id, drafts[attempt.id] ?? "", reviewFlags[attempt.id] ?? false)}
              rows={10}
              placeholder="Write your answer here. Drafts save automatically."
              className="mt-4 w-full rounded-lg border border-slate-200 bg-white p-3 text-sm outline-none focus:ring-2 focus:ring-indigo-500 dark:border-slate-700 dark:bg-slate-950"
            />
            <div className="mt-2 flex items-center justify-between text-[11px] text-slate-400">
              <span>{savedAt[attempt.id] ? `Saved at ${savedAt[attempt.id]}` : "Not saved yet"}</span>
              <span>{(drafts[attempt.id] || "").split(/\s+/).filter(Boolean).length} words</span>
            </div>
          </Card>
        )}
        <div className="mt-3 flex items-center justify-between">
          <Button variant="outline" size="sm" disabled={active === 0} onClick={() => setActive((i) => i - 1)}>
            <ChevronLeft className="h-4 w-4" /> Previous
          </Button>
          <span className="text-xs text-slate-500">{active + 1} / {mock.attempts.length}</span>
          <Button variant="outline" size="sm" disabled={active === mock.attempts.length - 1} onClick={() => setActive((i) => i + 1)}>
            Next <ChevronRight className="h-4 w-4" />
          </Button>
        </div>
      </div>
      <aside>
        <Card className="sticky top-36 p-4">
          <h3 className="text-xs font-semibold uppercase tracking-wide text-slate-400">Questions</h3>
          <p className="mt-1 text-[11px] text-slate-500">{answered} of {mock.attempts.length} answered</p>
          <ProgressBar value={mock.attempts.length ? (answered / mock.attempts.length) * 100 : 0} className="mt-2" />
          <div className="mt-3 grid grid-cols-5 gap-1.5">
            {mock.attempts.map((a, i) => {
              const has = (drafts[a.id] || "").trim().length > 0;
              const flagged = reviewFlags[a.id];
              return (
                <button key={a.id} onClick={() => setActive(i)}
                  className={cn("flex h-8 items-center justify-center rounded-md text-[11px] font-medium transition-colors",
                    i === active && "ring-2 ring-indigo-500 ring-offset-1 dark:ring-offset-slate-900",
                    flagged ? "bg-amber-100 text-amber-700 dark:bg-amber-950 dark:text-amber-300"
                      : has ? "bg-emerald-100 text-emerald-700 dark:bg-emerald-950 dark:text-emerald-300"
                        : "bg-slate-100 text-slate-500 dark:bg-slate-800")}>
                  {a.question_number}
                </button>
              );
            })}
          </div>
          <div className="mt-4 space-y-1 text-[11px] text-slate-500">
            <p className="flex items-center gap-1.5"><span className="h-2 w-2 rounded-full bg-emerald-400" /> answered</p>
            <p className="flex items-center gap-1.5"><span className="h-2 w-2 rounded-full bg-amber-400" /> marked for review</p>
            <p className="flex items-center gap-1.5"><span className="h-2 w-2 rounded-full bg-slate-300" /> not answered</p>
          </div>
        </Card>
        {error && <p className="mt-2 text-xs text-rose-600">{error}</p>}
      </aside>
    </div>
  );
}
