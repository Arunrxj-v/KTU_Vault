"use client";

import { useCallback, useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { useParams, useRouter } from "next/navigation";
import {
  BarChart3, BookOpen, Brain, ChevronDown, ChevronRight, ClipboardCheck,
  Download, FileQuestion, FileText, Layers, ListChecks, RotateCcw, Sparkles, Target, X,
  Youtube,
} from "lucide-react";
import { api, API_URL, formatBytes, formatDate } from "@/lib/api";
import {
  formatPercentage, formatUniqueProgress, normalizeProgress, uniqueConceptCount,
  type SubjectProgress,
} from "@/lib/metrics";
import { useAuth } from "@/components/providers";
import type {
  Analysis, ImportantPayload, ModuleItem, ModuleNote, PaperSummary, PredictedPaper,
  SubjectClasses, SyllabusPayload,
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

const TAB_GROUPS: { key: string; label: string; icon: typeof Layers; tabs: TabKey[] }[] = [
  { key: "study", label: "Study", icon: Layers, tabs: ["overview"] },
  { key: "syllabus", label: "Syllabus", icon: BookOpen, tabs: ["syllabus"] },
  { key: "progress", label: "Progress", icon: BarChart3, tabs: ["revision", "progress"] },
];

export default function SubjectWorkspacePage() {
  const params = useParams<{ id: string }>();
  const router = useRouter();
  const { user, loading } = useAuth();
  const subjectId = Number(params.id);
  const [tab, setTab] = useState<TabKey>("overview");
  const [subject, setSubject] = useState<SubjectDetail | null>(null);
  const [papers, setPapers] = useState<PaperSummary[]>([]);
  const [notes, setNotes] = useState<ModuleNote[] | null>(null);
  const [classes, setClasses] = useState<SubjectClasses | null>(null);
  const [syllabus, setSyllabus] = useState<SyllabusPayload | null>(null);
  const [analysis, setAnalysis] = useState<Analysis | null>(null);
  const [important, setImportant] = useState<ImportantPayload | null>(null);
  const [predicted, setPredicted] = useState<PredictedPaper[] | null>(null);
  const [progress, setProgress] = useState<SubjectProgress | null>(null);
  const activeGroup = TAB_GROUPS.find((group) => group.tabs.includes(tab)) ?? TAB_GROUPS[0];
  const [error, setError] = useState<string | null>(null);
  const [openModules, setOpenModules] = useState<number[]>([]);
  const totalConcepts = uniqueConceptCount(analysis);
  const subjectProgress = useMemo(
    () => normalizeProgress(progress, totalConcepts),
    [progress, totalConcepts]
  );

  useEffect(() => {
    if (!loading && !user) router.replace("/login");
  }, [loading, user, router]);

  useEffect(() => {
    if (!user || !subjectId) return;
    api<SubjectDetail>(`/api/subjects/${subjectId}`).then(setSubject).catch((e) => setError(e.message));
    api<PaperSummary[]>(`/api/subjects/${subjectId}/papers`).then(setPapers).catch(() => {});
    api<ModuleNote[]>(`/api/subjects/${subjectId}/notes`).then(setNotes).catch(() => setNotes([]));
    api<SubjectClasses>(`/api/subjects/${subjectId}/classes`).then(setClasses).catch(() => setClasses(null));
    api<Analysis>(`/api/subjects/${subjectId}/analysis`).then(setAnalysis).catch(() => {});
    // Look up this subject across both dashboard scopes: a regular-semester subject
    // may not be in the user's backlog list, so a backlog-only lookup would yield 0/0.
    Promise.all(
      (["backlog", "regular"] as const).map((scope) =>
        api<{ subjects: { id: number; progress: SubjectProgress }[] }>(
          `/api/me/dashboard?scope=${scope}`
        ).catch(() => ({ subjects: [] }))
      )
    ).then((responses) => {
      const mine = responses.flatMap((d) => d.subjects).find((s) => s.id === subjectId);
      setProgress(mine ? normalizeProgress(mine.progress) : null);
    });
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
    <div className="mx-auto min-w-0 max-w-7xl px-3 py-6 sm:px-6">
      {/* Header */}
      <div className="min-w-0 rounded-2xl border border-slate-200 bg-paper p-4 shadow-card dark:border-slate-800 dark:bg-slate-900 sm:p-6">
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div className="min-w-0">
            <div className="flex flex-wrap items-center gap-2 text-xs text-ink-secondary">
              <Badge tone="indigo">{subject.scheme} Scheme</Badge>
              {curriculum?.semester && <Badge>S{curriculum.semester}</Badge>}
              {curriculum?.branch_name && <Badge>{curriculum.branch_name}</Badge>}
              {subject.credits && <Badge>{subject.credits} credits</Badge>}
            </div>
            <h1 className="mt-2 text-xl font-bold tracking-tight sm:text-2xl">{subject.name}</h1>
            <p className="mt-0.5 text-sm font-medium text-brand dark:text-link">{subject.code}</p>
          </div>
          {subjectProgress.total_unique > 0 && (
            <ProgressRing value={subjectProgress.percentage} size={84} label="prepared" />
          )}
        </div>
        <div className="mt-5 grid min-w-0 grid-cols-2 gap-3 sm:grid-cols-4">
          {[
            { label: "Supplementary papers", value: subject.supplementary_paper_count, icon: FileText },
            { label: "Total papers", value: subject.paper_count, icon: FileQuestion },
            { label: "Questions extracted", value: subject.question_count, icon: ListChecks },
            { label: "Syllabus", value: subject.syllabus_available ? "Official" : "Unavailable", icon: BookOpen },
          ].map((s) => (
            <div key={s.label} className="min-w-0 rounded-lg border border-slate-100 p-3 dark:border-slate-800">
              <s.icon className="h-4 w-4 text-brand" />
              <p className="mt-1.5 break-words text-lg font-semibold leading-none">{s.value}</p>
              <p className="mt-1 break-words text-[12px] text-ink-secondary">{s.label}</p>
            </div>
          ))}
        </div>
      </div>

      {/* Tabs */}
      <div className="sticky top-[106px] z-30 -mx-4 mt-4 border-b border-slate-200 bg-slate-50/95 px-4 backdrop-blur dark:border-slate-800 dark:bg-slate-950/95 sm:top-16 sm:mx-0 sm:px-0">
        <div className="relative">
          <div className="w-full overflow-x-auto no-scrollbar">
            <div className="flex w-max min-w-full gap-1 py-1">
              {TAB_GROUPS.map((group) => (
                <button key={group.key} onClick={() => setTab(group.tabs[0])}
                  className={cn(
                    "flex items-center gap-1.5 whitespace-nowrap rounded-lg px-3 py-2 text-xs font-medium transition-colors sm:text-sm",
                    activeGroup.key === group.key
                      ? "bg-brand text-white shadow-sm"
                      : "text-ink-secondary hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-slate-800"
                  )}>
                  <group.icon className="h-3.5 w-3.5" /> {group.label}
                </button>
              ))}
            </div>
            {activeGroup.tabs.length > 1 && (
              <div className="flex w-max min-w-full gap-1 border-t border-line-subtle py-1">
                {activeGroup.tabs.map((key) => {
                  const item = TABS.find((entry) => entry.key === key);
                  if (!item) return null;
                  return (
                    <button key={key} onClick={() => setTab(key)}
                      className={cn(
                        "whitespace-nowrap rounded-md px-2.5 py-1 text-[12px] font-medium transition-colors",
                        tab === key
                          ? "bg-brand-info text-brand dark:bg-brand-selected dark:text-link"
                          : "text-ink-muted hover:bg-slate-100 hover:text-ink dark:hover:bg-slate-800"
                      )}>
                      {item.label}
                    </button>
                  );
                })}
              </div>
            )}
          </div>
          <span aria-hidden
            className="pointer-events-none absolute inset-y-0 right-0 w-8 bg-gradient-to-l from-slate-50 to-transparent dark:from-slate-950 sm:hidden" />
        </div>
      </div>

      <div className="mt-6">
        {tab === "overview" && (
          <div className="grid min-w-0 gap-6 lg:grid-cols-3">
            <div className="min-w-0 space-y-6 lg:col-span-2">
              <div>
                <SectionTitle title="Preparation snapshot" />
                <div className="grid min-w-0 gap-4 sm:grid-cols-3">
                  <Stat label="Concepts collected" value={analysis ? totalConcepts : "…"} hint="Semantic clusters" icon={<Brain className="h-4 w-4" />} />
                  <Stat label="Repeated concepts" value={analysis?.repeated_concepts ?? "…"} hint="Seen in 2+ papers" icon={<RotateCcw className="h-4 w-4" />} />
                  <Stat label="Papers" value={analysis?.paper_count ?? "…"} hint="Supplementary archive" icon={<FileText className="h-4 w-4" />} />
                </div>
              </div>
              <div>
                <SectionTitle title="Watch classes"
                  subtitle="Video classes found for this subject" />
                <ClassesSection classes={classes} />
              </div>
              <div>
                <SectionTitle title="Module notes"
                  subtitle="Syllabus-based and collected notes, grouped by module" />
                <ModuleNotesSection notes={notes} />
              </div>
              <div>
                <SectionTitle title="Previous Year Questions With Answers"
                  subtitle="Every paper keeps its source and verification status" />
                <div className="space-y-2">
                  {papers.map((p) => (
                    <Card key={p.id} className="flex flex-wrap items-center justify-between gap-2 p-3.5">
                      <div className="flex items-center gap-3">
                        <span className="flex h-9 w-9 items-center justify-center rounded-lg bg-brand-info text-brand dark:bg-brand-info dark:text-link">
                          <FileText className="h-4 w-4" />
                        </span>
                        <div>
                          <p className="text-sm font-medium">{p.exam_month} {p.exam_year}</p>
                          <p className="text-[12px] text-ink-secondary">{p.exam_type} · {p.question_count} questions · {p.max_marks ? `${p.max_marks} marks` : "marks unreadable"}{p.duration_minutes ? ` · ${p.duration_minutes / 60} h` : ""}</p>
                        </div>
                      </div>
                      <div className="flex items-center gap-2">
                        {p.pdf_available && (
                          <a href={`${API_URL}/api/papers/${p.id}/pdf`}
                            target="_blank" rel="noreferrer"
                            className="inline-flex items-center gap-1 rounded-md border border-line px-2 py-1 text-[12px] font-medium text-link transition-colors hover:bg-surface">
                            <Download className="h-3 w-3" /> PDF
                          </a>
                        )}
                        <Link href={`/subjects/${subjectId}/papers/${p.id}`}
                          className="inline-flex items-center gap-0.5 rounded-md bg-brand px-2.5 py-1 text-[12px] font-medium text-white transition-colors hover:bg-brand-hover">
                          Open <ChevronRight className="h-3 w-3" />
                        </Link>
                      </div>
                    </Card>
                  ))}
                  {papers.length === 0 && <EmptyState title="No papers collected yet" />}
                  {notes && notes.some((note) => note.resource_kind === "previous_year_questions") && (
                    <div className="pt-2">
                      <NoteGroupCard
                        title="Additional PYQ files"
                        tone="amber"
                        items={notes.filter((note) => note.resource_kind === "previous_year_questions")}
                      />
                    </div>
                  )}
                </div>
              </div>
            </div>
            <div className="min-w-0 space-y-6">
              <Card className="min-w-0 p-5">
                <h3 className="text-sm font-semibold">Preparation progress</h3>
                <ProgressBar value={subjectProgress.percentage} className="mt-3" />
                <p className="mt-2 break-words text-xs text-ink-secondary">
                  {subjectProgress.total_unique > 0
                    ? `${formatUniqueProgress(subjectProgress)} completed (${formatPercentage(subjectProgress.percentage)})`
                    : "No question-based progress yet (0.0%)"}
                </p>
                <p className="mt-1 break-words text-[12px] text-ink-muted">
                  {!progress && subjectProgress.total_unique > 0
                    ? "Add this subject to your list to track completion. Progress is not proof of mastery."
                    : "Progress is not proof of mastery or a guaranteed pass."}
                </p>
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
                            <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-brand-info text-xs font-bold text-brand dark:bg-brand-info dark:text-link">
                              M{m.number}
                            </span>
                            <div>
                              <p className="text-sm font-semibold">{m.title || `Module ${m.number}`}</p>
                              <p className="text-[12px] text-ink-secondary">{m.question_count} historical questions</p>
                            </div>
                          </div>
                          {open ? <ChevronDown className="h-4 w-4 text-ink-muted" /> : <ChevronRight className="h-4 w-4 text-ink-muted" />}
                        </button>
                        {open && (
                          <div className="border-t border-slate-100 px-4 py-3 dark:border-slate-800">
                            <p className="whitespace-pre-wrap text-sm leading-6 text-ink-secondary dark:text-slate-300">{m.content}</p>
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
                        <div><dt className="text-xs font-medium uppercase text-ink-muted">Prerequisites</dt>
                          <dd className="mt-0.5 text-ink-secondary dark:text-slate-300">{syllabus.prerequisites}</dd></div>
                      )}
                      <div><dt className="text-xs font-medium uppercase text-ink-muted">Examination pattern</dt>
                        <dd className="mt-0.5 whitespace-pre-wrap text-xs leading-5 text-ink-secondary dark:text-slate-300">
                          {syllabus.exam_pattern || "Not available in the parsed syllabus."}
                        </dd></div>
                    </dl>
                    {syllabus.official_url && (
                      <a href={syllabus.official_url} target="_blank" rel="noreferrer"
                        className="mt-3 inline-block text-xs font-medium text-brand hover:underline">
                        Original syllabus document ↗
                      </a>
                    )}
                  </Card>
                  {syllabus.course_outcomes && (
                    <Card className="p-5">
                      <h3 className="text-sm font-semibold">Course outcomes</h3>
                      <p className="mt-2 whitespace-pre-wrap text-xs leading-5 text-ink-secondary dark:text-slate-300">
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
        {tab === "progress" && (
          <ProgressTab analysis={analysis} progress={subjectProgress} totalConcepts={totalConcepts} subject={subject} />
        )}
      </div>
    </div>
  );
}

function ClassesSection({ classes }: { classes: SubjectClasses | null }) {
  if (classes === null) return <LoadingBlock label="Finding video classes…" />;
  const modules = classes.modules ?? [];
  if (modules.length === 0) {
    return (
      <Card className="flex flex-wrap items-center justify-between gap-3 p-4">
        <div className="flex min-w-0 items-center gap-3">
          <span className="flex h-9 w-9 items-center justify-center rounded-lg bg-red-50 text-red-600 dark:bg-red-950/40 dark:text-red-400">
            <Youtube className="h-4 w-4" />
          </span>
          <div className="min-w-0">
            <p className="truncate text-sm font-medium">{classes.title || `Classes for ${classes.code}`}</p>
            <p className="text-[12px] text-ink-secondary">
              {classes.channel ? `${classes.channel} · ` : ""}Best available match
            </p>
          </div>
        </div>
        {classes.url && (
          <a href={classes.url} target="_blank" rel="noreferrer"
            className="inline-flex items-center gap-1.5 rounded-md bg-brand px-3 py-1.5 text-[12px] font-medium text-white transition-colors hover:bg-brand-hover">
            <Youtube className="h-3.5 w-3.5" /> Watch classes
          </a>
        )}
      </Card>
    );
  }
  return (
    <div className="min-w-0 space-y-3">
      {modules.map((group) => (
        <Card key={group.module} className="min-w-0 p-3.5">
          <div className="flex items-center justify-between gap-2">
            <p className="text-sm font-semibold">
              {group.module === 0 ? "General classes" : `Module ${group.module}`}
            </p>
            <Badge>{group.videos.length} {group.videos.length === 1 ? "class" : "classes"}</Badge>
          </div>
          <div className="mt-2 flex min-w-0 flex-wrap gap-2">
            {group.videos.map((video, index) => (
              <a key={video.url} href={video.url} target="_blank" rel="noreferrer"
                title={video.title}
                className="inline-flex min-w-0 max-w-full items-center gap-1.5 rounded-md border border-line bg-paper px-2.5 py-1.5 text-[12px] font-medium text-ink transition-colors hover:bg-surface dark:bg-slate-900">
                <Youtube className="h-3.5 w-3.5 shrink-0 text-red-500" />
                <span className="min-w-0 truncate">{video.title || `Video ${index + 1}`}</span>
              </a>
            ))}
          </div>
        </Card>
      ))}
    </div>
  );
}

function NoteRow({ note }: { note: ModuleNote }) {
  const [preview, setPreview] = useState(false);
  const label =
    note.resource_kind === "previous_year_questions" ? "Previous year questions"
    : note.resource_kind === "unclassified" ? "Extra resource"
    : null;
  const officePreview = `https://docs.google.com/viewer?url=${encodeURIComponent(
    `${API_URL}${note.download_url}`
  )}&embedded=true`;
  return (
    <div className="flex min-w-0 flex-wrap items-center justify-between gap-2 py-2 first:pt-0 last:pb-0">
      <div className="min-w-0">
        <div className="flex flex-wrap items-center gap-1.5">
          {label && <p className="truncate text-[13px] font-medium">{label}</p>}
          {note.resource_kind === "previous_year_questions" && (
            <Badge tone="amber">PYQ</Badge>
          )}
          {note.modules_covered && note.modules_covered.length > 0 && (
            <span className="text-[11px] text-ink-muted">
              Modules {note.modules_covered.join(", ")}
            </span>
          )}
        </div>
        <p className="text-[11px] text-ink-secondary">
          {note.page_count ? `${note.page_count} pages` : "pages unknown"} · {formatBytes(note.size_bytes)}
        </p>
      </div>
      <div className="flex items-center gap-1.5">
        {note.viewable && (
          <a href={`${API_URL}${note.view_url}`} target="_blank" rel="noreferrer"
            className="inline-flex items-center gap-1 rounded-md border border-line px-2 py-1 text-[12px] font-medium text-link transition-colors hover:bg-surface">
            View
          </a>
        )}
        {!note.viewable && (
          <button onClick={() => setPreview(true)}
            className="inline-flex items-center gap-1 rounded-md border border-line px-2 py-1 text-[12px] font-medium text-link transition-colors hover:bg-surface">
            Preview
          </button>
        )}
        <a href={`${API_URL}${note.download_url}`}
          title={note.viewable ? "Download" : "This file type cannot be previewed in the browser"}
          className="inline-flex items-center gap-1 rounded-md bg-brand px-2.5 py-1 text-[12px] font-medium text-white transition-colors hover:bg-brand-hover">
          <Download className="h-3 w-3" />
          {note.mime_type === "application/pdf" ? "PDF" : "Download"}
        </a>
      </div>
      {preview && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 p-3"
          role="dialog" aria-modal="true" aria-label={`Preview ${note.filename}`}
          onClick={() => setPreview(false)}>
          <div className="flex h-[85vh] min-w-0 w-full max-w-4xl flex-col overflow-hidden rounded-card border border-line bg-paper shadow-2xl"
            onClick={(event) => event.stopPropagation()}>
            <div className="flex items-center justify-between gap-2 border-b border-line px-4 py-2.5">
              <p className="min-w-0 truncate text-sm font-semibold text-ink">{note.filename}</p>
              <button onClick={() => setPreview(false)} aria-label="Close preview"
                className="rounded-md p-1.5 text-ink-muted hover:bg-surface hover:text-ink">
                <X className="h-4 w-4" />
              </button>
            </div>
            <iframe src={officePreview} title={`Preview ${note.filename}`}
              className="min-h-0 flex-1 bg-white" />
            <div className="border-t border-line px-4 py-2 text-[12px] text-ink-muted">
              Office files are previewed through Google’s document viewer. If it does not load,
              use Download.
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

function NoteGroupCard({ title, items, tone = "neutral" }: {
  title: string; items: ModuleNote[]; tone?: "neutral" | "amber";
}) {
  return (
    <Card className="min-w-0 p-3.5">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <p className="min-w-0 break-words text-sm font-semibold">{title}</p>
        <Badge tone={tone} className="shrink-0">{items.length} {items.length === 1 ? "resource" : "resources"}</Badge>
      </div>
      <div className="mt-2 divide-y divide-line-subtle">
        {items.map((note) => <NoteRow key={note.id} note={note} />)}
      </div>
    </Card>
  );
}

function ModuleNotesSection({ notes }: { notes: ModuleNote[] | null }) {
  if (notes === null) return <LoadingBlock label="Loading module notes…" />;
  if (notes.length === 0) return <EmptyState title="No module notes yet" />;
  const moduleNotes = notes.filter(
    (note) => note.resource_kind === "module_notes" || note.resource_kind === "module_notes_combined"
  );
  const unclassified = notes.filter((note) => note.resource_kind === "unclassified");
  const groups = new Map<number | null, ModuleNote[]>();
  for (const note of moduleNotes) {
    const key = note.module ?? null;
    groups.set(key, [...(groups.get(key) ?? []), note]);
  }
  const ordered = [...groups.entries()].sort((a, b) => {
    if (a[0] === null) return 1;
    if (b[0] === null) return -1;
    return a[0] - b[0];
  });
  return (
    <div className="min-w-0 space-y-3">
      {ordered.map(([module, items]) => (
        <NoteGroupCard
          key={module ?? "unassigned-module"}
          title={module ? `Module ${module}` : "Module notes (unassigned)"}
          items={items}
        />
      ))}
      {unclassified.length > 0 && (
        <NoteGroupCard title="Extra resources" items={unclassified} />
      )}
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
                ? "bg-brand text-white"
                : "border border-slate-200 bg-paper text-ink-secondary dark:border-slate-700 dark:bg-slate-900 dark:text-slate-300")}>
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
                className="text-[12px] font-medium text-brand hover:underline">
                {openAnswer === q.id ? "Hide Answer" : "See Answer"}
              </button>
              <button onClick={() => setOpenEvidence(openEvidence === q.id ? null : q.id)}
                className="text-[12px] font-medium text-brand hover:underline">
                {openEvidence === q.id ? "Hide evidence" : "Why this question?"}
              </button>
              {q.related_question_ids.length > 0 && (
                <span className="text-[12px] text-ink-muted">
                  {q.related_question_ids.length} related historical question(s)
                </span>
              )}
            </div>
            {openAnswer === q.id && (
              <div className="mt-2 rounded-lg bg-slate-50 p-3 dark:bg-slate-950">
                {q.answer ? (
                  <>
                    <Markdown>{q.answer.content_md}</Markdown>
                    <p className="mt-2 text-[11px] text-ink-muted">{q.answer.notice}</p>
                  </>
                ) : (
                  <p className="text-xs text-ink-secondary">No answer is available for this question yet.</p>
                )}
              </div>
            )}
            {openEvidence === q.id && (
              <div className="mt-2 rounded-lg bg-slate-50 p-3 text-[12px] leading-5 text-ink-secondary dark:bg-slate-950 dark:text-slate-300">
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
                  <span className="text-[12px] text-ink-muted">repetitions: {item.repetitions}</span>
                </div>
                <p className="mt-2 line-clamp-3 text-sm">{item.question_text}</p>
                <div className="mt-3 flex items-center gap-1.5">
                  <span className="mr-1 text-[12px] text-ink-secondary">Recall quality:</span>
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
        <p className="mt-3 text-[12px] text-ink-muted">{data.spaced_repetition_note}</p>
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

function ProgressTab({ analysis, progress, totalConcepts, subject }: {
  analysis: Analysis | null;
  progress: SubjectProgress;
  totalConcepts: number;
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
                    <span className="text-ink-secondary">{m.questions} questions</span>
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
            <div className="mt-4 grid min-w-0 grid-cols-2 gap-3 sm:grid-cols-4">
              {analysis.marks_distribution.map((m) => (
                <div key={String(m.marks)} className="min-w-0 rounded-lg border border-slate-100 p-3 dark:border-slate-800">
                  <p className="break-words text-lg font-semibold">{m.marks ?? "?"}</p>
                  <p className="break-words text-[12px] text-ink-secondary">marks × {m.questions}</p>
                </div>
              ))}
            </div>
          ) : <LoadingBlock />}
        </Card>
      </div>
      <div className="space-y-6">
        <Card className="min-w-0 p-5 text-center">
          <ProgressRing value={progress.percentage} size={120} stroke={9} label="unique concepts" />
          <p className="mt-3 break-words text-sm font-medium">
            {progress.total_unique > 0
              ? `${progress.completed_unique} / ${progress.total_unique} completed · ${formatPercentage(progress.percentage)}`
              : `No question-based progress yet · ${formatPercentage(progress.percentage)}`}
          </p>
          <p className="mt-1 text-[12px] text-ink-muted">
            Question completion is not proof of mastery.
          </p>
        </Card>
        <Card className="min-w-0 p-5">
          <h3 className="text-sm font-semibold">Dataset notes</h3>
          <ul className="mt-2 space-y-1.5 break-words text-xs text-ink-secondary">
            <li>• {subject.paper_count} papers collected, {subject.supplementary_paper_count} supplementary.</li>
            <li>• {analysis ? totalConcepts : "…"} unique concepts after clustering.</li>
            <li>• Repeats are deduplicated so progress is not inflated.</li>
            <li>• Predicted-paper accuracy is not claimed without documented backtesting.</li>
          </ul>
        </Card>
      </div>
    </div>
  );
}
