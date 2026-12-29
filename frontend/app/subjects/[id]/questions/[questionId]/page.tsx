"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import {
  AlertTriangle, ArrowLeft, ArrowRight, Bookmark, BookmarkCheck, Check, CheckCircle2,
  ChevronLeft, ChevronRight, Youtube,
} from "lucide-react";
import { api } from "@/lib/api";
import { useAuth } from "@/components/providers";
import type { QuestionItem, QuestionPage } from "@/lib/types";
import { Badge, Button, LoadingBlock, cn } from "@/components/ui";
import { Markdown } from "@/components/markdown";
import { QuestionSnippet } from "@/components/question-snippet";
import { VideoReportButton } from "@/components/video-report-button";

interface SubjectDetail {
  id: number;
  code: string;
  name: string;
}

function topicOf(q: QuestionItem) {
  return q.topic || `Question ${q.question_number}${q.subquestion || ""}`;
}

export default function QuestionAnswerPage() {
  const params = useParams<{ id: string; questionId: string }>();
  const subjectId = Number(params.id);
  const questionId = Number(params.questionId);
  const { user } = useAuth();
  const [question, setQuestion] = useState<QuestionItem | null>(null);
  const [paperQuestions, setPaperQuestions] = useState<QuestionItem[]>([]);
  const [subject, setSubject] = useState<SubjectDetail | null>(null);
  const [topicVideo, setTopicVideo] = useState<{ title: string; url: string; channel?: string; reason?: string; kind?: string } | null>(null);
  const [busy, setBusy] = useState<string | null>(null);
  const [notice, setNotice] = useState<string | null>(null);

  useEffect(() => {
    if (!questionId) return;
    api<QuestionItem>(`/api/questions/${questionId}`).then(setQuestion).catch(() => {});
    api<SubjectDetail>(`/api/subjects/${subjectId}`).then(setSubject).catch(() => {});
    api<{ video: { title: string; url: string; channel?: string; reason?: string; kind?: string } | null }>(
      `/api/questions/${questionId}/topic-video`
    ).then((d) => setTopicVideo(d.video)).catch(() => setTopicVideo(null));
  }, [questionId, subjectId]);

  useEffect(() => {
    if (!question?.paper_id) return;
    api<QuestionPage>(`/api/subjects/${subjectId}/questions?paper_id=${question.paper_id}&limit=100&include_answers=false`)
      .then((page) => setPaperQuestions(page.items))
      .catch(() => {});
  }, [question?.paper_id, subjectId]);

  const index = useMemo(
    () => paperQuestions.findIndex((q) => q.id === questionId),
    [paperQuestions, questionId]
  );
  const prev = index > 0 ? paperQuestions[index - 1] : null;
  const next = index >= 0 && index < paperQuestions.length - 1 ? paperQuestions[index + 1] : null;

  const reviewed = question?.user_progress === "completed" || question?.user_progress === "confident";

  const toggleReviewed = async () => {
    if (!question) return;
    if (!user) { setNotice("Sign in to save your progress."); return; }
    setBusy("reviewed");
    try {
      const status = reviewed ? "not_started" : "completed";
      await api(`/api/questions/${question.id}/progress`, { method: "PUT", json: { status } });
      setQuestion({ ...question, user_progress: status });
    } finally {
      setBusy(null);
    }
  };

  const toggleBookmark = async () => {
    if (!question) return;
    if (!user) { setNotice("Sign in to bookmark questions."); return; }
    setBusy("bookmark");
    try {
      if (question.bookmarked) {
        await api(`/api/questions/${question.id}/bookmark`, { method: "DELETE" });
      } else {
        await api(`/api/questions/${question.id}/bookmark`, { method: "PUT" });
      }
      setQuestion({ ...question, bookmarked: !question.bookmarked });
    } finally {
      setBusy(null);
    }
  };

  const groups = useMemo(() => {
    const map = new Map<string, QuestionItem[]>();
    for (const q of paperQuestions) {
      const key = q.section || "Questions";
      map.set(key, [...(map.get(key) || []), q]);
    }
    return Array.from(map.entries());
  }, [paperQuestions]);

  if (!question) return <div className="mx-auto min-w-0 max-w-6xl px-3 py-8"><LoadingBlock /></div>;

  const session = `${question.exam_month} ${question.exam_year}`;

  return (
    <div className="mx-auto min-w-0 max-w-[1180px] px-3 py-5 sm:px-6">
      <nav className="text-[12px] text-ink-muted" aria-label="Breadcrumb">
        <Link href="/subjects" className="text-link hover:underline">Subjects</Link>
        <span className="mx-1.5">/</span>
        <Link href={`/subjects/${subjectId}/papers/${question.paper_id}`} className="text-link hover:underline">
          {subject?.code || "Subject"}
        </Link>
        <span className="mx-1.5">/</span>
        <span>{session}</span>
        <span className="mx-1.5">/</span>
        <span className="text-ink-secondary">Q{question.question_number}{question.subquestion || ""}</span>
      </nav>

      <div className="mt-3 grid gap-5 lg:grid-cols-[minmax(0,1fr)_290px]">
        {/* Main reading card */}
        <article className="rounded-card border border-line bg-paper p-5 sm:p-7">
          <div className="flex flex-wrap items-center justify-between gap-2 border-b border-line-subtle pb-3">
            <div className="flex flex-wrap items-center gap-1.5 text-[12px] text-ink-muted">
              <span className="rounded bg-brand-info px-1.5 py-0.5 font-semibold text-brand">
                Q{question.question_number}{question.subquestion || ""}
              </span>
              <span>{question.section || "Question"}{question.marks != null ? ` · ${question.marks} marks` : ""} · {session}</span>
            </div>
            {question.verification_status === "needs_review" && (
              <Badge tone="amber" title={(question.review_flags || []).join(", ")}>
                <AlertTriangle className="h-3 w-3" /> Needs OCR review
              </Badge>
            )}
          </div>

          <h1 className="mt-4 text-[24px] font-bold leading-tight tracking-heading text-ink sm:text-[27px]">
            {topicOf(question)}
          </h1>

          <section className="mt-3" aria-label="Original question">
            <QuestionSnippet text={question.question_text} figures={question.figures} />
          </section>

          <div className="my-6 border-t border-line" />

          {topicVideo && (
            <div className="mb-5">
              <a
                href={topicVideo.url}
                target="_blank"
                rel="noreferrer"
                title={topicVideo.reason || topicVideo.title}
                className="inline-flex max-w-full items-center gap-1.5 rounded-md border border-line bg-paper px-2.5 py-1.5 text-[12px] font-medium text-ink transition-colors hover:bg-surface"
              >
                <Youtube className="h-3.5 w-3.5 shrink-0 text-red-500" />
                <span className="min-w-0 truncate">{topicVideo.kind || "Recommended explanation"}: {topicVideo.title}</span>
              </a>
              <VideoReportButton questionId={questionId} videoUrl={topicVideo.url} />
            </div>
          )}

          <section aria-label="Model answer">
            <h2 className="text-[18px] font-semibold text-ink">Model answer</h2>
            {question.answer ? (
              <>
                <div className="mt-2">
                  <Markdown>{question.answer.content_md}</Markdown>
                </div>
                <p className="mt-4 rounded-md bg-surface px-3 py-2 text-[12px] leading-5 text-ink-muted">
                  {question.answer.notice}
                  {question.answer.quality_status === "requires_review" && " This answer is flagged for review."}
                </p>
              </>
            ) : (
              <p className="mt-2 rounded-md bg-warn-bg px-3 py-2 text-[13px] text-warn-text">
                No answer is available for this question yet.
              </p>
            )}
          </section>

          {notice && <p className="mt-3 text-[12px] text-warn-text">{notice}</p>}

          <div className="mt-6 border-t border-line pt-4">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div className="flex items-center gap-2">
                <Button size="sm" variant={reviewed ? "success" : "outline"} loading={busy === "reviewed"}
                  onClick={() => void toggleReviewed()}>
                  {reviewed ? <CheckCircle2 className="h-3.5 w-3.5" /> : <Check className="h-3.5 w-3.5" />}
                  {reviewed ? "Reviewed" : "Mark as reviewed"}
                </Button>
                <button onClick={() => void toggleBookmark()} disabled={busy === "bookmark"}
                  aria-label={question.bookmarked ? "Remove bookmark" : "Bookmark question"}
                  className={cn("flex h-8 w-8 items-center justify-center rounded-md border transition-colors",
                    question.bookmarked
                      ? "border-brand bg-brand-info text-brand"
                      : "border-line-strong text-ink-muted hover:bg-surface hover:text-ink")}>
                  {question.bookmarked ? <BookmarkCheck className="h-4 w-4" /> : <Bookmark className="h-4 w-4" />}
                </button>
              </div>
              {next ? (
                <Link href={`/subjects/${subjectId}/questions/${next.id}`}>
                  <Button size="sm">Next question (Q{next.question_number}) <ArrowRight className="h-3.5 w-3.5" /></Button>
                </Link>
              ) : (
                <Link href={`/subjects/${subjectId}/papers/${question.paper_id}`}>
                  <Button size="sm" variant="outline"><ArrowLeft className="h-3.5 w-3.5" /> Back to paper</Button>
                </Link>
              )}
            </div>
          </div>
        </article>

        {/* Paper navigator */}
        <aside className="lg:sticky lg:top-20 lg:self-start">
          <div className="rounded-card border border-line bg-paper p-4">
            <p className="text-[12px] text-ink-muted">{subject?.code} · {session}</p>
            <h2 className="mt-0.5 text-[16px] font-semibold text-ink">Paper navigator</h2>
            <div className="mt-2 flex items-center justify-between border-b border-line-subtle pb-2 text-[12px]">
              {prev ? (
                <Link href={`/subjects/${subjectId}/questions/${prev.id}`}
                  className="flex items-center gap-0.5 text-link hover:underline">
                  <ChevronLeft className="h-3 w-3" /> Previous (Q{prev.question_number})
                </Link>
              ) : <span className="text-ink-muted">← Previous</span>}
              {next ? (
                <Link href={`/subjects/${subjectId}/questions/${next.id}`}
                  className="flex items-center gap-0.5 text-link hover:underline">
                  Next (Q{next.question_number}) <ChevronRight className="h-3 w-3" />
                </Link>
              ) : <span className="text-ink-muted">Next →</span>}
            </div>

            <div className="mt-2 max-h-[60vh] space-y-3 overflow-y-auto pr-1">
              {groups.map(([section, items], groupIndex) => (
                <div key={section}>
                  {groupIndex > 0 && <div className="mb-2 border-t border-line-subtle" />}
                  <p className="py-1 text-[11px] font-semibold uppercase tracking-wide text-ink-muted">
                    {section}{items[0]?.marks != null ? ` · ${items[0].marks} marks` : ""}
                  </p>
                  <ul className="space-y-0.5">
                    {items.map((q) => {
                      const active = q.id === questionId;
                      return (
                        <li key={q.id}>
                          <Link href={`/subjects/${subjectId}/questions/${q.id}`}
                            className={cn(
                              "flex items-center gap-1.5 rounded px-2 py-1.5 text-[12px] transition-colors",
                              active
                                ? "bg-brand-selected font-medium text-brand"
                                : "text-ink-body hover:bg-surface"
                            )}>
                            <span className={cn("min-w-[26px] text-[12px]", active ? "text-brand" : "text-ink-muted")}>
                              Q{q.question_number}{q.subquestion || ""}
                            </span>
                            <span className="truncate">{topicOf(q)}</span>
                            {q.answer_available && <span className="ml-auto h-1.5 w-1.5 shrink-0 rounded-full bg-okay-text/70" />}
                          </Link>
                        </li>
                      );
                    })}
                  </ul>
                </div>
              ))}
              {paperQuestions.length === 0 && <p className="text-[12px] text-ink-muted">Navigator unavailable.</p>}
            </div>
          </div>
        </aside>
      </div>
    </div>
  );
}
