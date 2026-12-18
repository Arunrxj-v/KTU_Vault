"use client";

import { useCallback, useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { useParams, useRouter } from "next/navigation";
import {
  BarChart3, BookOpen, Brain, ChevronDown, ChevronRight, ClipboardCheck,
  FileQuestion, FileText, Layers, ListChecks, RotateCcw, Sparkles, Target,
} from "lucide-react";
import { api, formatDate } from "@/lib/api";
import { useAuth } from "@/components/providers";
import type {
  Analysis, ImportantPayload, ModuleItem, PaperSummary, PredictedPaper, SyllabusPayload,
} from "@/lib/types";
import {
  Badge, Button, Card, EmptyState, LoadingBlock, ProgressBar, ProgressRing, SectionTitle, Stat, cn,
} from "@/components/ui";
import { QuestionsTab } from "@/components/workspace/questions-tab";
import { MockTab } from "@/components/workspace/mock-tab";
import { ImportantTab } from "@/components/workspace/important-tab";
import { Markdown } from "@/components/markdown";

interface SubjectDetail {
  id: number;
  code: string;
  name: string;
  scheme: string;
  credits?: number | null;
  category?: string | null;
  curriculum: { branch_id: number; branch_name?: string; semester?: number }[];
  syllabus?: { id: number; official_url?: string; verification_status: string; module_count: number } | null;
  paper_count: number;
  supplementary_paper_count: number;
  question_count: number;
  syllabus_available: boolean;
}

const TABS = [
  { key: "overview", label: "Overview", icon: Layers },
  { key: "questions", label: "Previous Year Questions", icon: FileQuestion },
  { key: "syllabus", label: "Syllabus", icon: BookOpen },
  { key: "important", label: "Important Questions", icon: Target },
  { key: "predicted", label: "Predicted Paper", icon: Sparkles },
  { key: "mock", label: "Mock Exam", icon: ClipboardCheck },
  { key: "revision", label: "Revision", icon: RotateCcw },
  { key: "progress", label: "Progress", icon: BarChart3 },
] as const;

type TabKey = (typeof TABS)[number]["key"];

export default function SubjectWorkspacePage() {
  const params = useParams<{ id: string }>();
  const router = useRouter();
  const { user, loading } = useAuth();
  const subjectId = Number(params.id);
  const [tab, setTab] = useState<TabKey>("overview");
  const [subject, setSubject] = useState<SubjectDetail | null>(null);
  const [papers, setPapers] = useState<PaperSummary[]>([]);
  const [syllabus, setSyllabus] = useState<SyllabusPayload | null>(null);
  const [analysis, setAnalysis] = useState<Analysis | null>(null);
  const [important, setImportant] = useState<ImportantPayload | null>(null);
  const [predicted, setPredicted] = useState<PredictedPaper[] | null>(null);
  const [progress, setProgress] = useState<{ completed_unique: number; total_unique: number; percentage: number } | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [openModules, setOpenModules] = useState<number[]>([]);

  useEffect(() => {
    if (!loading && !user) router.replace("/login");
  }, [loading, user, router]);

  useEffect(() => {
    if (!user || !subjectId) return;
    api<SubjectDetail>(`/api/subjects/${subjectId}`).then(setSubject).catch((e) => setError(e.message));
    api<PaperSummary[]>(`/api/subjects/${subjectId}/papers`).then(setPapers).catch(() => {});
    api<Analysis>(`/api/subjects/${subjectId}/analysis`).then(setAnalysis).catch(() => {});
    api<{ subjects: { id: number; progress: { completed_unique: number; total_unique: number; percentage: number } }[] }>("/api/me/dashboard")
      .then((d) => {
        const mine = d.subjects.find((s) => s.id === subjectId);
        if (mine) setProgress(mine.progress);
        else setProgress({ completed_unique: 0, total_unique: 0, percentage: 0 });
      })
      .catch(() => setProgress(null));
  }, [user, subjectId]);

  useEffect(() => {
    if (tab === "syllabus" && !syllabus && subjectId) {
      api<SyllabusPayload>(`/api/subjects/${subjectId}/syllabus`).then((s) => {
        setSyllabus(s);
        setOpenModules(s.modules.slice(0, 1).map((m) => m.id));
      }).catch((e) => setError(e.message));
    }
    if (tab === "important" && !important && subjectId) {
      api<ImportantPayload>(`/api/subjects/${subjectId}/important-questions`).then(setImportant).catch((e) => setError(e.message));
    }
    if (tab === "predicted" && !predicted && subjectId) {
      api<PredictedPaper[]>(`/api/subjects/${subjectId}/predicted-papers`).then(setPredicted).catch((e) => setError(e.message));
    }
  }, [tab, syllabus, important, predicted, subjectId]);

  const activeTab = TABS.find((t) => t.key === tab)!;

  if (loading || (!subject && !error)) {
    return <div className="mx-auto max-w-7xl px-4 py-12"><LoadingBlock /></div>;
  }
  if (error && !subject) {
    return <div className="mx-auto max-w-3xl px-4 py-12"><Card className="p-6 text-sm text-rose-600">{error}</Card></div>;
  }
  if (!subject) return null;

  const curriculum = subject.curriculum[0];

  return (
    <div className="mx-auto max-w-7xl px-4 py-6 sm:px-6">
      {/* Header */}
      <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-card dark:border-slate-800 dark:bg-slate-900 sm:p-6">
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div className="min-w-0">
            <div className="flex flex-wrap items-center gap-2 text-xs text-slate-500">
              <Badge tone="indigo">{subject.scheme} Scheme</Badge>
              {curriculum?.semester && <Badge>S{curriculum.semester}</Badge>}
              {curriculum?.branch_name && <Badge>{curriculum.branch_name}</Badge>}
              {subject.credits && <Badge>{subject.credits} credits</Badge>}
            </div>
            <h1 className="mt-2 text-xl font-bold tracking-tight sm:text-2xl">{subject.name}</h1>
            <p className="mt-0.5 text-sm font-medium text-indigo-600 dark:text-indigo-400">{subject.code}</p>
          </div>
          {progress && <ProgressRing value={progress.percentage} size={84} label="prepared" />}
        </div>
        <div className="mt-5 grid grid-cols-2 gap-3 sm:grid-cols-4">
          {[
            { label: "Supplementary papers", value: subject.supplementary_paper_count, icon: FileText },
            { label: "Total papers", value: subject.paper_count, icon: FileQuestion },
            { label: "Questions extracted", value: subject.question_count, icon: ListChecks },
            { label: "Syllabus", value: subject.syllabus_available ? "Official" : "Unavailable", icon: BookOpen },
          ].map((s) => (
            <div key={s.label} className="rounded-lg border border-slate-100 p-3 dark:border-slate-800">
              <s.icon className="h-4 w-4 text-indigo-500" />
              <p className="mt-1.5 text-lg font-semibold leading-none">{s.value}</p>
              <p className="mt-1 text-[11px] text-slate-500">{s.label}</p>
            </div>
          ))}
        </div>
      </div>

      {/* Tabs */}
      <div className="sticky top-16 z-30 -mx-4 mt-4 overflow-x-auto border-b border-slate-200 bg-slate-50/95 px-4 backdrop-blur no-scrollbar dark:border-slate-800 dark:bg-slate-950/95 sm:mx-0 sm:px-0">
        <div className="flex min-w-max gap-1 py-1">
          {TABS.map((t) => (
            <button key={t.key} onClick={() => setTab(t.key)}
              className={cn(
                "flex items-center gap-1.5 whitespace-nowrap rounded-lg px-3 py-2 text-xs font-medium transition-colors sm:text-sm",
                tab === t.key
                  ? "bg-indigo-600 text-white shadow-sm"
                  : "text-slate-600 hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-slate-800"
              )}>
              <t.icon className="h-3.5 w-3.5" /> {t.label}
            </button>
          ))}
        </div>
      </div>

      <div className="mt-6">
        {tab === "overview" && (
          <div className="grid gap-6 lg:grid-cols-3">
            <div className="space-y-6 lg:col-span-2">
              <div>
                <SectionTitle title="Preparation snapshot" />
                <div className="grid gap-4 sm:grid-cols-3">
                  <Stat label="Concepts collected" value={analysis?.distinct_concepts ?? "…"} hint="Semantic clusters" icon={<Brain className="h-4 w-4" />} />
                  <Stat label="Repeated concepts" value={analysis?.repeated_concepts ?? "…"} hint="Seen in 2+ papers" icon={<RotateCcw className="h-4 w-4" />} />
                  <Stat label="Papers" value={analysis?.paper_count ?? "…"} hint="Supplementary archive" icon={<FileText className="h-4 w-4" />} />
                </div>
              </div>
              <div>
                <SectionTitle title="Collected papers"
                  subtitle="Every paper keeps its source and verification status" />
                <div className="space-y-2">
                  {papers.map((p) => (
                    <Card key={p.id} className="flex flex-wrap items-center justify-between gap-2 p-3.5">
                      <div className="flex items-center gap-3">
                        <span className="flex h-9 w-9 items-center justify-center rounded-lg bg-indigo-50 text-indigo-600 dark:bg-indigo-950 dark:text-indigo-300">
                          <FileText className="h-4 w-4" />
                        </span>
                        <div>
                          <p className="text-sm font-medium">{p.exam_month} {p.exam_year}</p>
                          <p className="text-[11px] text-slate-500">{p.exam_type} · {p.question_count} questions · {p.max_marks ? `${p.max_marks} marks` : "marks unreadable"}{p.duration_minutes ? ` · ${p.duration_minutes / 60} h` : ""}</p>
                        </div>
                      </div>
                      <Badge tone={p.verification_status === "parsed" ? "green" : "amber"}>
                        {p.verification_status.replace(/_/g, " ")}
                      </Badge>
                    </Card>
                  ))}
                  {papers.length === 0 && <EmptyState title="No papers collected yet" />}
                </div>
              </div>
            </div>
            <div className="space-y-6">
              <Card className="p-5">
                <h3 className="text-sm font-semibold">Quick actions</h3>
                <div className="mt-3 flex flex-col gap-2">
                  <Button variant="secondary" size="sm" className="justify-start" onClick={() => setTab("questions")}>
                    <FileQuestion className="h-4 w-4" /> Browse previous questions
                  </Button>
                  <Button variant="secondary" size="sm" className="justify-start" onClick={() => setTab("important")}>
                    <Target className="h-4 w-4" /> Study important questions
                  </Button>
                  <Button variant="secondary" size="sm" className="justify-start" onClick={() => setTab("predicted")}>
                    <Sparkles className="h-4 w-4" /> Open predicted papers
                  </Button>
                  <Button variant="secondary" size="sm" className="justify-start" onClick={() => setTab("mock")}>
                    <ClipboardCheck className="h-4 w-4" /> Attempt a mock exam
                  </Button>
                </div>
              </Card>
              <Card className="p-5">
                <h3 className="text-sm font-semibold">Preparation progress</h3>
                {progress ? (
                  <>
                    <ProgressBar value={progress.percentage} className="mt-3" />
                    <p className="mt-2 text-xs text-slate-500">
                      {progress.completed_unique} of {progress.total_unique} unique concepts completed
                    </p>
                    <p className="mt-1 text-[11px] text-slate-400">
                      Progress is not proof of mastery or a guaranteed pass.
                    </p>
                  </>
                ) : <p className="mt-2 text-sm text-slate-500">Add this subject to your list to track progress.</p>}
              </Card>
            </div>
          </div>
        )}

        {tab === "questions" && <QuestionsTab subjectId={subjectId} papers={papers} />}

        {tab === "syllabus" && (
          <div>
            {!syllabus ? <LoadingBlock label="Loading official syllabus…" /> : (
              <div className="grid gap-6 lg:grid-cols-3">
                <div className="space-y-3 lg:col-span-2">
                  {syllabus.modules.map((m) => {
                    const open = openModules.includes(m.id);
                    return (
                      <Card key={m.id} className="overflow-hidden">
                        <button
                          onClick={() => setOpenModules((cur) => open ? cur.filter((id) => id !== m.id) : [...cur, m.id])}
                          className="flex w-full items-center justify-between gap-3 p-4 text-left">
                          <div className="flex items-center gap-3">
                            <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-indigo-50 text-xs font-bold text-indigo-600 dark:bg-indigo-950 dark:text-indigo-300">
                              M{m.number}
                            </span>
                            <div>
                              <p className="text-sm font-semibold">{m.title || `Module ${m.number}`}</p>
                              <p className="text-[11px] text-slate-500">{m.question_count} historical questions</p>
                            </div>
                          </div>
                          {open ? <ChevronDown className="h-4 w-4 text-slate-400" /> : <ChevronRight className="h-4 w-4 text-slate-400" />}
                        </button>
                        {open && (
                          <div className="border-t border-slate-100 px-4 py-3 dark:border-slate-800">
                            <p className="whitespace-pre-wrap text-sm leading-6 text-slate-600 dark:text-slate-300">{m.content}</p>
                            <div className="mt-3 flex flex-wrap gap-2">
                              <Button size="sm" variant="secondary" onClick={() => setTab("questions")}>
                                Questions from this module
                              </Button>
                            </div>
                          </div>
                        )}
                      </Card>
                    );
                  })}
                </div>
                <div className="space-y-6">
                  <Card className="p-5">
                    <h3 className="text-sm font-semibold">Course information</h3>
                    <dl className="mt-3 space-y-3 text-sm">
                      {syllabus.prerequisites && (
                        <div><dt className="text-xs font-medium uppercase text-slate-400">Prerequisites</dt>
                          <dd className="mt-0.5 text-slate-600 dark:text-slate-300">{syllabus.prerequisites}</dd></div>
                      )}
                      <div><dt className="text-xs font-medium uppercase text-slate-400">Examination pattern</dt>
                        <dd className="mt-0.5 whitespace-pre-wrap text-xs leading-5 text-slate-600 dark:text-slate-300">
                          {syllabus.exam_pattern || "Not available in the parsed syllabus."}
                        </dd></div>
                    </dl>
                    {syllabus.official_url && (
                      <a href={syllabus.official_url} target="_blank" rel="noreferrer"
                        className="mt-3 inline-block text-xs font-medium text-indigo-600 hover:underline">
                        Original syllabus document ↗
                      </a>
                    )}
                  </Card>
                  {syllabus.course_outcomes && (
                    <Card className="p-5">
                      <h3 className="text-sm font-semibold">Course outcomes</h3>
                      <p className="mt-2 whitespace-pre-wrap text-xs leading-5 text-slate-600 dark:text-slate-300">
                        {syllabus.course_outcomes}
                      </p>
                    </Card>
                  )}
                </div>
              </div>
            )}
          </div>
        )}

        {tab === "important" && <ImportantTab subjectId={subjectId} data={important} />}

        {tab === "predicted" && (
          <div>
            {predicted === null ? <LoadingBlock label="Loading predicted papers…" /> : predicted.length === 0 ? (
              <EmptyState icon={<Sparkles className="h-8 w-8" />} title="No predicted papers generated yet"
                description="Prediction needs verified historical questions for this subject." />
            ) : (
              <PredictedView papers={predicted} />
            )}
          </div>
        )}

        {tab === "mock" && <MockTab subjectId={subjectId} />}
        {tab === "revision" && <RevisionTab />}
        {tab === "progress" && <ProgressTab analysis={analysis} progress={progress} subject={subject} />}
      </div>
    </div>
  );
}

function PredictedView({ papers }: { papers: PredictedPaper[] }) {
  const [set, setSet] = useState(papers[0]?.set_label ?? "A");
  const paper = papers.find((p) => p.set_label === set) ?? papers[0];
  const [openEvidence, setOpenEvidence] = useState<number | null>(null);
  const [openAnswer, setOpenAnswer] = useState<number | null>(null);
  return (
    <div>
      <Card className="border-amber-200 bg-amber-50/70 p-4 text-xs leading-5 text-amber-800 dark:border-amber-900 dark:bg-amber-950/30 dark:text-amber-200">
        <strong>Practice papers only.</strong> {paper.disclaimer} Generated {formatDate(paper.generated_at)} · model {paper.model}.
      </Card>
      <div className="mt-4 flex gap-2">
        {papers.sort((a, b) => a.set_label.localeCompare(b.set_label)).map((p) => (
          <button key={p.id} onClick={() => setSet(p.set_label)}
            className={cn("rounded-lg px-4 py-2 text-sm font-medium",
              set === p.set_label
                ? "bg-indigo-600 text-white"
                : "border border-slate-200 bg-white text-slate-600 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-300")}>
            Paper {p.set_label}
          </button>
        ))}
      </div>
      <div className="mt-4 space-y-2">
        {paper.questions.map((q) => (
          <Card key={q.id} className="p-4">
            <div className="flex flex-wrap items-center gap-1.5">
              <span className="rounded-md bg-slate-900 px-2 py-0.5 text-xs font-semibold text-white dark:bg-slate-100 dark:text-slate-900">
                {q.question_number}
              </span>
              <Badge tone="indigo">{q.section}</Badge>
              {q.marks != null && <Badge tone="amber">{q.marks} marks</Badge>}
              {q.module != null && <Badge>Module {q.module}</Badge>}
              {q.importance_score != null && <Badge tone="green">evidence {Math.round(q.importance_score)}/100</Badge>}
            </div>
            <p className="mt-2 text-sm leading-6">{q.question_text}</p>
            <div className="mt-2 flex flex-wrap items-center gap-3">
              <button onClick={() => setOpenAnswer(openAnswer === q.id ? null : q.id)}
                className="text-[11px] font-medium text-indigo-600 hover:underline">
                {openAnswer === q.id ? "Hide Answer" : "See Answer"}
              </button>
              <button onClick={() => setOpenEvidence(openEvidence === q.id ? null : q.id)}
                className="text-[11px] font-medium text-indigo-600 hover:underline">
                {openEvidence === q.id ? "Hide evidence" : "Why this question?"}
              </button>
              {q.related_question_ids.length > 0 && (
                <span className="text-[11px] text-slate-400">
                  {q.related_question_ids.length} related historical question(s)
                </span>
              )}
            </div>
            {openAnswer === q.id && (
              <div className="mt-2 rounded-lg bg-slate-50 p-3 dark:bg-slate-950">
                {q.answer ? (
                  <>
                    <Markdown>{q.answer.content_md}</Markdown>
                    <p className="mt-2 text-[10px] text-slate-400">{q.answer.notice}</p>
                  </>
                ) : (
                  <p className="text-xs text-slate-500">Answer is currently being prepared.</p>
                )}
              </div>
            )}
            {openEvidence === q.id && (
              <div className="mt-2 rounded-lg bg-slate-50 p-3 text-[11px] leading-5 text-slate-600 dark:bg-slate-950 dark:text-slate-300">
                {q.reason}
                {q.evidence && typeof q.evidence.statement === "string" && (
                  <p className="mt-1">Evidence: {String(q.evidence.statement)}</p>
                )}
              </div>
            )}
          </Card>
        ))}
      </div>
    </div>
  );
}

function RevisionTab() {
  const [data, setData] = useState<{ due_items: any[]; bookmarked: any[]; spaced_repetition_note: string } | null>(null);
  const load = useCallback(() => {
    api<{ due_items: any[]; bookmarked: any[]; spaced_repetition_note: string }>("/api/me/revision")
      .then(setData).catch(() => setData({ due_items: [], bookmarked: [], spaced_repetition_note: "" }));
  }, []);
  useEffect(load, [load]);
  const review = async (revisionId: number, quality: number) => {
    await api(`/api/revision/${revisionId}/review`, { method: "POST", json: { quality } });
    load();
  };
  if (!data) return <LoadingBlock label="Loading revision queue…" />;
  return (
    <div className="grid gap-6 lg:grid-cols-2">
      <div>
        <SectionTitle title="Due for revision" subtitle="Spaced repetition queue" />
        {data.due_items.length === 0 ? (
          <EmptyState title="Nothing due right now" description="Mark questions for revision from any question card." />
        ) : (
          <div className="space-y-2">
            {data.due_items.map((item) => (
              <Card key={item.revision_id} className="p-4">
                <div className="flex flex-wrap items-center gap-1.5">
                  {item.is_due ? <Badge tone="amber">due now</Badge> : <Badge>scheduled</Badge>}
                  {item.marks != null && <Badge tone="indigo">{item.marks} marks</Badge>}
                  {item.module != null && <Badge>Module {item.module}</Badge>}
                  <span className="text-[11px] text-slate-400">repetitions: {item.repetitions}</span>
                </div>
                <p className="mt-2 line-clamp-3 text-sm">{item.question_text}</p>
                <div className="mt-3 flex items-center gap-1.5">
                  <span className="mr-1 text-[11px] text-slate-500">Recall quality:</span>
                  {[1, 3, 4, 5].map((q) => (
                    <Button key={q} size="sm" variant={q >= 4 ? "success" : q === 3 ? "outline" : "danger"}
                      onClick={() => void review(item.revision_id, q)}>
                      {q === 1 ? "Forgot" : q === 3 ? "Hard" : q === 4 ? "Good" : "Easy"}
                    </Button>
                  ))}
                </div>
              </Card>
            ))}
          </div>
        )}
        <p className="mt-3 text-[11px] text-slate-400">{data.spaced_repetition_note}</p>
      </div>
      <div>
        <SectionTitle title="Bookmarked" subtitle="Saved questions across your subjects" />
        {data.bookmarked.length === 0 ? (
          <EmptyState title="No bookmarks yet" />
        ) : (
          <div className="space-y-2">
            {data.bookmarked.map((b) => (
              <Card key={b.id} className="p-4">
                <div className="flex items-center gap-1.5">
                  {b.marks != null && <Badge tone="indigo">{b.marks} marks</Badge>}
                  {b.module != null && <Badge>Module {b.module}</Badge>}
                </div>
                <p className="mt-2 line-clamp-3 text-sm">{b.question_text}</p>
              </Card>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

function ProgressTab({ analysis, progress, subject }: {
  analysis: Analysis | null;
  progress: { completed_unique: number; total_unique: number; percentage: number } | null;
  subject: SubjectDetail;
}) {
  const moduleTotal = useMemo(
    () => analysis?.module_distribution.reduce((sum, m) => sum + m.questions, 0) || 0,
    [analysis]
  );
  return (
    <div className="grid gap-6 lg:grid-cols-3">
      <div className="space-y-6 lg:col-span-2">
        <Card className="p-5">
          <h3 className="text-sm font-semibold">Module-wise question distribution</h3>
          {analysis ? (
            <div className="mt-4 space-y-3">
              {analysis.module_distribution.map((m) => (
                <div key={String(m.module)}>
                  <div className="flex justify-between text-xs">
                    <span className="font-medium">{m.module == null ? "Unassigned" : `Module ${m.module}`}</span>
                    <span className="text-slate-500">{m.questions} questions</span>
                  </div>
                  <ProgressBar value={moduleTotal ? (m.questions / moduleTotal) * 100 : 0} className="mt-1" />
                </div>
              ))}
            </div>
          ) : <LoadingBlock />}
        </Card>
        <Card className="p-5">
          <h3 className="text-sm font-semibold">Marks distribution</h3>
          {analysis ? (
            <div className="mt-4 grid grid-cols-2 gap-3 sm:grid-cols-4">
              {analysis.marks_distribution.map((m) => (
                <div key={String(m.marks)} className="rounded-lg border border-slate-100 p-3 dark:border-slate-800">
                  <p className="text-lg font-semibold">{m.marks ?? "?"}</p>
                  <p className="text-[11px] text-slate-500">marks × {m.questions}</p>
                </div>
              ))}
            </div>
          ) : <LoadingBlock />}
        </Card>
      </div>
      <div className="space-y-6">
        <Card className="p-5 text-center">
          <ProgressRing value={progress?.percentage ?? 0} size={120} stroke={9} label="unique concepts" />
          <p className="mt-3 text-sm font-medium">
            {progress ? `${progress.completed_unique} / ${progress.total_unique} completed` : "No progress data"}
          </p>
          <p className="mt-1 text-[11px] text-slate-400">
            Question completion is not proof of mastery.
          </p>
        </Card>
        <Card className="p-5">
          <h3 className="text-sm font-semibold">Dataset notes</h3>
          <ul className="mt-2 space-y-1.5 text-xs text-slate-500">
            <li>• {subject.paper_count} papers collected, {subject.supplementary_paper_count} supplementary.</li>
            <li>• {analysis?.distinct_concepts ?? "…"} distinct concepts after clustering.</li>
            <li>• Repeats are deduplicated so progress is not inflated.</li>
            <li>• Predicted-paper accuracy is not claimed without documented backtesting.</li>
          </ul>
        </Card>
      </div>
    </div>
  );
}
