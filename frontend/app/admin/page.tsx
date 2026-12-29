"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { Activity, AlertTriangle, Database, FileText, HardDrive, ShieldCheck } from "lucide-react";
import { api, formatBytes, formatDate } from "@/lib/api";
import { useAuth } from "@/components/providers";
import { Badge, Card, EmptyState, LoadingBlock, SectionTitle, Stat } from "@/components/ui";
import { VideoReviewQueue } from "@/components/video-review-queue";

interface CoverageRow {
  scheme: string; branch: string | null; semester: number | null;
  subject_code: string; subject_name: string; subject_id: number;
  syllabus: boolean; papers: number; supplementary_papers: number;
  questions: number; answers: number; reviewed_answers: number; missing: string[];
}

interface Stats {
  users: number; schemes: number; branches: number; subjects: number;
  source_documents: number; examination_papers: number; questions: number;
  answers: number; predicted_papers: number; open_review_jobs: number;
  storage_bytes: number; storage_mb: number;
}

export default function AdminPage() {
  const router = useRouter();
  const { user, loading } = useAuth();
  const [coverage, setCoverage] = useState<CoverageRow[] | null>(null);
  const [stats, setStats] = useState<Stats | null>(null);
  const [review, setReview] = useState<any[] | null>(null);
  const [jobs, setJobs] = useState<any[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [filter, setFilter] = useState("");

  useEffect(() => {
    if (!loading && !user) router.replace("/login");
    if (!loading && user && user.role !== "admin") router.replace("/dashboard");
  }, [loading, user, router]);

  useEffect(() => {
    if (!user || user.role !== "admin") return;
    Promise.all([
      api<CoverageRow[]>("/api/admin/coverage"),
      api<Stats>("/api/admin/stats"),
      api<any[]>("/api/admin/review-queue"),
      api<any[]>("/api/admin/jobs"),
    ]).then(([c, s, r, j]) => {
      setCoverage(c); setStats(s); setReview(r); setJobs(j);
    }).catch((e) => setError(e.message));
  }, [user]);

  if (loading || !user || user.role !== "admin") return <div className="mx-auto min-w-0 max-w-7xl px-3 py-12"><LoadingBlock /></div>;
  if (error) return <div className="mx-auto min-w-0 max-w-3xl px-3 py-12"><Card className="p-6 text-sm text-rose-600">{error}</Card></div>;

  const rows = (coverage || []).filter((r) =>
    !filter || `${r.subject_code} ${r.subject_name} ${r.scheme}`.toLowerCase().includes(filter.toLowerCase()));

  return (
    <div className="mx-auto min-w-0 max-w-7xl px-3 py-8 sm:px-6">
      <div className="flex items-center gap-2">
        <ShieldCheck className="h-6 w-6 text-brand" />
        <h1 className="text-2xl font-bold tracking-tight">Administration</h1>
        <Link href="/admin/seo" className="text-link underline">Publication readiness</Link>
      </div>
      <p className="mt-1 text-sm text-ink-secondary">Dataset coverage, review queue and background jobs.</p>

      <div className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <Stat label="Questions" value={stats?.questions ?? "…"} hint={`${stats?.answers ?? 0} answers`} icon={<Database className="h-4 w-4" />} />
        <Stat label="Papers" value={stats?.examination_papers ?? "…"} hint={`${stats?.source_documents ?? 0} source documents`} icon={<FileText className="h-4 w-4" />} />
        <Stat label="Open review jobs" value={stats?.open_review_jobs ?? "…"} hint="Need admin attention" icon={<AlertTriangle className="h-4 w-4" />} />
        <Stat label="Dataset storage" value={formatBytes(stats?.storage_bytes)} hint="Original documents only" icon={<HardDrive className="h-4 w-4" />} />
      </div>

      <div className="mt-8">
        <SectionTitle title="Dataset coverage matrix" subtitle="Per subject: syllabus, papers, questions, answers and missing resources"
          action={
            <input value={filter} onChange={(e) => setFilter(e.target.value)} placeholder="Filter by code, name, scheme…"
              className="h-9 w-64 rounded-lg border border-slate-200 bg-paper px-3 text-xs outline-none focus:ring-2 focus:ring-brand dark:border-slate-700 dark:bg-slate-900" />
          } />
        <Card className="overflow-x-auto">
          {coverage === null ? <div className="p-4"><LoadingBlock /></div> : (
            <table className="w-full min-w-[900px] text-left text-xs">
              <thead className="border-b border-slate-200 bg-slate-50 text-[12px] uppercase tracking-wide text-ink-secondary dark:border-slate-800 dark:bg-slate-950">
                <tr>
                  {["Subject", "Scheme", "Branch", "Sem", "Syllabus", "Papers", "Supp.", "Questions", "Answers", "Reviewed", "Missing"].map((h) => (
                    <th key={h} className="px-3 py-2.5 font-medium">{h}</th>
                  ))}
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
                {rows.map((r) => (
                  <tr key={`${r.subject_id}-${r.branch}-${r.semester}`} className="hover:bg-slate-50 dark:hover:bg-slate-800/50">
                    <td className="px-3 py-2.5">
                      <p className="font-medium">{r.subject_code}</p>
                      <p className="max-w-[220px] truncate text-[12px] text-ink-secondary">{r.subject_name}</p>
                    </td>
                    <td className="px-3 py-2.5">{r.scheme}</td>
                    <td className="px-3 py-2.5">{r.branch ?? "—"}</td>
                    <td className="px-3 py-2.5">{r.semester ? `S${r.semester}` : "—"}</td>
                    <td className="px-3 py-2.5">{r.syllabus ? <Badge tone="green">yes</Badge> : <Badge tone="rose">no</Badge>}</td>
                    <td className="px-3 py-2.5">{r.papers}</td>
                    <td className="px-3 py-2.5">{r.supplementary_papers}</td>
                    <td className="px-3 py-2.5">{r.questions}</td>
                    <td className="px-3 py-2.5">{r.answers}</td>
                    <td className="px-3 py-2.5">{r.reviewed_answers}</td>
                    <td className="px-3 py-2.5">
                      {r.missing.length === 0 ? <Badge tone="green">complete</Badge> : (
                        <div className="flex flex-wrap gap-1">
                          {r.missing.map((m) => <Badge key={m} tone="amber">{m}</Badge>)}
                        </div>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </Card>
      </div>

      <div className="mt-8 grid gap-6 lg:grid-cols-2">
        <div>
          <SectionTitle title="Content review queue" subtitle="Flagged extractions awaiting verification" />
          <Card className="divide-y divide-slate-100 dark:divide-slate-800">
            {review === null ? <div className="p-4"><LoadingBlock /></div> : review.length === 0 ? (
              <div className="p-4"><EmptyState title="Queue is clear" /></div>
            ) : review.map((r) => (
              <div key={r.id} className="flex items-start justify-between gap-3 p-3.5">
                <div>
                  <p className="text-xs font-medium">{r.entity_type} #{r.entity_id}</p>
                  <p className="mt-0.5 line-clamp-2 text-[12px] text-ink-secondary">{r.reason}</p>
                </div>
                <Badge tone="amber">open</Badge>
              </div>
            ))}
          </Card>
        </div>
        <div>
          <SectionTitle title="Background jobs" subtitle="Ingestion and generation history" />
          <Card className="divide-y divide-slate-100 dark:divide-slate-800">
            {jobs === null ? <div className="p-4"><LoadingBlock /></div> : jobs.length === 0 ? (
              <div className="p-4"><EmptyState title="No jobs yet" /></div>
            ) : jobs.map((j) => (
              <div key={j.id} className="flex items-center justify-between gap-3 p-3.5">
                <div className="min-w-0">
                  <p className="truncate text-xs font-medium">{j.source}</p>
                  <p className="text-[12px] text-ink-secondary">{formatDate(j.started_at)}</p>
                </div>
                <Badge tone={j.status === "completed" ? "green" : j.status === "failed" ? "rose" : "amber"}>
                  <Activity className="h-3 w-3" /> {j.status}
                </Badge>
              </div>
            ))}
          </Card>
        </div>
      </div>

      <div className="mt-8">
        <VideoReviewQueue />
      </div>
    </div>
  );
}
