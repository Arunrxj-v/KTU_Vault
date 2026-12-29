"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import { AlertTriangle, ArrowRight, Download, Eye, Search, Youtube } from "lucide-react";
import { api, API_URL } from "@/lib/api";
import type { PaperSummary, QuestionItem, QuestionPage } from "@/lib/types";
import { Badge, LoadingBlock, cn } from "@/components/ui";
import { QuestionSnippet } from "@/components/question-snippet";
import { Markdown } from "@/components/markdown";

interface SubjectDetail {
  id: number;
  code: string;
  name: string;
  scheme: string;
  curriculum: { branch_id: number; branch_name?: string; semester?: number }[];
  paper_count: number;
  question_count: number;
}

export default function PaperQuestionListPage() {
  const params = useParams<{ id: string; paperId: string }>();
  const subjectId = Number(params.id);
  const paperId = Number(params.paperId);
  const [subject, setSubject] = useState<SubjectDetail | null>(null);
  const [papers, setPapers] = useState<PaperSummary[]>([]);
  const [questions, setQuestions] = useState<QuestionItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [part, setPart] = useState<string>("all");
  const [search, setSearch] = useState("");
  const [topicVideos, setTopicVideos] = useState<Record<string, { title: string; url: string; channel?: string; reason?: string; kind?: string }>>({});

  useEffect(() => {
    if (!subjectId) return;
    api<SubjectDetail>(`/api/subjects/${subjectId}`).then(setSubject).catch(() => {});
    api<PaperSummary[]>(`/api/subjects/${subjectId}/papers`).then(setPapers).catch(() => {});
    api<{ videos: Record<string, { title: string; url: string; channel?: string; reason?: string; kind?: string }> }>(
      `/api/subjects/${subjectId}/question-topic-videos`
    ).then((d) => setTopicVideos(d.videos || {})).catch(() => {});
  }, [subjectId]);

  useEffect(() => {
    if (!subjectId || !paperId) return;
    setLoading(true);
    api<QuestionPage>(`/api/subjects/${subjectId}/questions?paper_id=${paperId}&limit=100&include_answers=true`)
      .then((page) => setQuestions(page.items))
      .catch(() => setQuestions([]))
      .finally(() => setLoading(false));
  }, [subjectId, paperId]);

  const selectedPaper = papers.find((p) => p.id === paperId);
  const curriculum = subject?.curriculum[0];

  const parts = useMemo(() => {
    const counts = new Map<string, { count: number; marks: number[] }>();
    for (const q of questions) {
      const key = q.section || "Unassigned";
      const entry = counts.get(key) || { count: 0, marks: [] };
      entry.count += 1;
      if (q.marks != null) entry.marks.push(q.marks);
      counts.set(key, entry);
    }
    return Array.from(counts.entries()).map(([label, v]) => ({
      label,
      count: v.count,
      marks: v.marks.length ? Math.max(...v.marks) : null,
    }));
  }, [questions]);

  const filtered = useMemo(() => {
    const q = search.trim().toLowerCase();
    return questions.filter((item) => {
      if (part !== "all" && (item.section || "Unassigned") !== part) return false;
      if (q && !item.question_text.toLowerCase().includes(q)) return false;
      return true;
    });
  }, [questions, part, search]);

  if (!subject) return <div className="mx-auto min-w-0 max-w-6xl px-3 py-8"><LoadingBlock /></div>;

  return (
    <div className="mx-auto min-w-0 max-w-6xl px-3 py-6 sm:px-6">
      {/* Subject information card */}
      <section className="rounded-card border border-line bg-paper p-5 sm:p-6">
        <nav className="text-[12px] text-ink-muted" aria-label="Breadcrumb">
          <Link href="/subjects" className="text-link hover:underline">Subjects</Link>
          <span className="mx-1.5">/</span>
          <span className="text-ink-secondary">{subject.code}</span>
        </nav>
        <h1 className="mt-1.5 text-[27px] font-bold tracking-heading text-ink sm:text-[29px]">
          {subject.name}
        </h1>
        <p className="mt-1 text-[12px] text-ink-secondary">
          {subject.scheme} Scheme
          {curriculum?.semester ? ` · S${curriculum.semester}` : ""}
          {curriculum?.branch_name ? ` ${curriculum.branch_name}` : ""}
          {` · ${subject.question_count} questions across ${subject.paper_count} papers`}
        </p>

        {/* Session pills */}
        <div className="mt-4 flex flex-wrap gap-1.5">
          {papers.map((p) => (
            <Link key={p.id} href={`/subjects/${subjectId}/papers/${p.id}`}
              className={cn(
                "rounded-full px-3 py-1 text-[12px] font-medium transition-colors",
                p.id === paperId
                  ? "bg-brand text-white"
                  : "border border-line bg-surface text-ink-secondary hover:border-line-strong hover:text-ink"
              )}>
              {p.exam_month} {p.exam_year} ({p.question_count})
            </Link>
          ))}
        </div>

        {selectedPaper?.pdf_available && (
          <div className="mt-3 flex flex-wrap gap-2">
            <a href={`${API_URL}/api/papers/${selectedPaper.id}/pdf?inline=1`}
              target="_blank" rel="noreferrer"
              className="inline-flex max-w-full items-center gap-1.5 rounded-md border border-line bg-surface px-2.5 py-1.5 text-[12px] font-medium text-link transition-colors hover:border-line-strong hover:text-ink">
              <Eye className="h-3.5 w-3.5" /> View original paper
            </a>
            <a href={`${API_URL}/api/papers/${selectedPaper.id}/pdf`}
              target="_blank" rel="noreferrer"
              className="inline-flex max-w-full items-center gap-1.5 rounded-md border border-line bg-surface px-2.5 py-1.5 text-[12px] font-medium text-link transition-colors hover:border-line-strong hover:text-ink">
              <Download className="h-3.5 w-3.5" /> Download PDF
            </a>
          </div>
        )}

        <div className="mt-4 border-t border-line-subtle pt-3">
          <div className="flex flex-col gap-2 sm:flex-row sm:items-center sm:justify-between">
            <div className="flex flex-wrap items-center gap-1.5">
              <button onClick={() => setPart("all")}
                className={cn("rounded-full px-2.5 py-1 text-[12px] font-medium",
                  part === "all" ? "bg-brand text-white" : "border border-line bg-surface text-ink-secondary")}>
                All parts
              </button>
              {parts.map((p) => (
                <button key={p.label} onClick={() => setPart(p.label)}
                  className={cn("rounded-full px-2.5 py-1 text-[12px] font-medium",
                    part === p.label ? "bg-brand text-white" : "border border-line bg-surface text-ink-secondary")}>
                  {p.label}{p.marks != null ? ` · ${p.marks} marks` : ""}
                </button>
              ))}
            </div>
            <div className="relative sm:w-72">
              <Search className="pointer-events-none absolute left-2.5 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-ink-muted" />
              <input value={search} onChange={(e) => setSearch(e.target.value)}
                placeholder="Filter questions in this paper…"
                aria-label="Filter questions"
                className="h-8 w-full rounded-md border border-line bg-surface pl-8 pr-2.5 text-[12px] text-ink placeholder:text-ink-muted focus:border-brand focus:bg-paper focus:outline-none" />
            </div>
          </div>
        </div>
      </section>

      {/* Question list */}
      <div className="mt-5 space-y-3">
        {loading ? <LoadingBlock label="Loading questions…" /> : filtered.length === 0 ? (
          <div className="rounded-card border border-dashed border-line bg-paper p-10 text-center text-sm text-ink-secondary">
            {questions.length === 0
              ? "No extracted questions are available for this paper yet."
              : "No questions match this filter."}
          </div>
        ) : filtered.map((q) => (
          <article key={q.id}
            className="flex flex-col gap-3 rounded-card border border-line bg-paper p-4 sm:flex-row sm:items-start sm:justify-between sm:p-5">
            <div className="min-w-0 flex-1">
              <div className="flex flex-wrap items-center gap-1.5">
                <span className="rounded bg-brand-info px-1.5 py-0.5 text-[12px] font-semibold text-brand">
                  Q{q.question_number}{q.subquestion || ""}
                </span>
                <span className="text-[12px] text-ink-muted">
                  {q.section || "Unassigned"}{q.marks != null ? ` · ${q.marks} marks` : ""}
                </span>
                {q.verification_status === "needs_review" && (
                  <Badge tone="amber" title={(q.review_flags || []).join(", ")}>
                    <AlertTriangle className="h-3 w-3" /> Needs OCR review
                  </Badge>
                )}
              </div>
              <QuestionSnippet
                text={q.question_text}
                figures={q.figures}
                className="mt-2 text-[14px] leading-6"
              />
              {topicVideos[String(q.id)] && (
                <div className="mt-3">
                  <a
                    href={topicVideos[String(q.id)].url}
                    target="_blank"
                    rel="noreferrer"
                    title={topicVideos[String(q.id)].reason || topicVideos[String(q.id)].title}
                    className="inline-flex max-w-full items-center gap-1.5 rounded-md border border-line bg-paper px-2.5 py-1.5 text-[12px] font-medium text-ink transition-colors hover:bg-surface"
                  >
                    <Youtube className="h-3.5 w-3.5 shrink-0 text-red-500" />
                    <span className="min-w-0 truncate">{topicVideos[String(q.id)].kind || "Recommended explanation"}: {topicVideos[String(q.id)].title}</span>
                  </a>
                </div>
              )}
              <div className="mt-3 rounded-md border border-line bg-surface/60 p-3">
                {q.answer ? (
                  <Markdown>{q.answer.content_md}</Markdown>
                ) : (
                  <p className="text-[12px] text-ink-muted">
                    No answer is available for this question yet.
                  </p>
                )}
              </div>
            </div>
          </article>
        ))}
      </div>

      {selectedPaper && (
        <p className="mt-5 text-center text-[12px] text-ink-muted">
          {selectedPaper.exam_month} {selectedPaper.exam_year} {selectedPaper.exam_type} paper ·
          {" "}{selectedPaper.max_marks ? `${selectedPaper.max_marks} marks · ` : ""}
          {selectedPaper.duration_minutes ? `${selectedPaper.duration_minutes / 60} hours` : ""}
        </p>
      )}
    </div>
  );
}
