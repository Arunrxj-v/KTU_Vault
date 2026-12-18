"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { ArrowRight, FileText, Search } from "lucide-react";
import { api } from "@/lib/api";
import { useAuth } from "@/components/providers";
import type { Branch, RecentPaper, Scheme, SubjectSummary } from "@/lib/types";
import { cn } from "@/components/ui";

const SEMESTERS = [1, 2, 3, 4, 5, 6, 7, 8];

function Pill({ active, children, onClick }: { active: boolean; children: React.ReactNode; onClick: () => void }) {
  return (
    <button onClick={onClick}
      className={cn(
        "whitespace-nowrap rounded-full px-2.5 py-1 text-[11px] font-medium transition-colors duration-150",
        active
          ? "bg-white text-brand shadow-sm"
          : "bg-white/15 text-blue-100 hover:bg-white/25"
      )}>
      {children}
    </button>
  );
}

export default function SubjectFinderPage() {
  const { user } = useAuth();
  const [schemes, setSchemes] = useState<Scheme[]>([]);
  const [branches, setBranches] = useState<Branch[]>([]);
  const [subjects, setSubjects] = useState<SubjectSummary[]>([]);
  const [recent, setRecent] = useState<RecentPaper[]>([]);
  const [schemeId, setSchemeId] = useState<number | null>(null);
  const [branchId, setBranchId] = useState<number | null>(null);
  const [semester, setSemester] = useState<number | null>(5);
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api<Scheme[]>("/api/catalog/schemes").then((list) => {
      setSchemes(list);
      const preferred = list.find((s) => s.id === user?.preferred_scheme_id)
        || list.find((s) => s.code === "2019") || list[0];
      setSchemeId(preferred?.id ?? null);
    }).catch(() => setLoading(false));
    api<RecentPaper[]>("/api/papers/recent?limit=24").then(setRecent).catch(() => {});
  }, [user?.preferred_scheme_id]);

  useEffect(() => {
    if (!schemeId) return;
    api<Branch[]>(`/api/catalog/branches?scheme_id=${schemeId}`).then((list) => {
      setBranches(list);
      const preferred = list.find((b) => b.id === user?.preferred_branch_id) || list[0];
      setBranchId(preferred?.id ?? null);
    }).catch(() => setLoading(false));
  }, [schemeId, user?.preferred_branch_id]);

  useEffect(() => {
    if (!schemeId || !branchId) return;
    setLoading(true);
    const qs = new URLSearchParams({ scheme_id: String(schemeId), branch_id: String(branchId) });
    if (semester) qs.set("semester", String(semester));
    api<SubjectSummary[]>(`/api/catalog/subjects?${qs}`)
      .then(setSubjects)
      .catch(() => setSubjects([]))
      .finally(() => setLoading(false));
  }, [schemeId, branchId, semester]);

  const branch = branches.find((b) => b.id === branchId);
  const scheme = schemes.find((s) => s.id === schemeId);

  const filteredSubjects = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) return subjects;
    return subjects.filter((s) =>
      `${s.code} ${s.name} ${(s.recent_sessions || []).join(" ")}`.toLowerCase().includes(q));
  }, [subjects, query]);

  const totalPapers = subjects.reduce((sum, s) => sum + s.paper_count, 0);

  const subjectIds = useMemo(() => new Set(subjects.map((s) => s.id)), [subjects]);
  const recentRows = useMemo(() => {
    const scoped = recent.filter((r) => subjectIds.has(r.subject_id));
    const rows = scoped.length > 0 ? scoped : recent;
    const q = query.trim().toLowerCase();
    return (q
      ? rows.filter((r) => `${r.subject_code} ${r.subject_name} ${r.exam_month} ${r.exam_year}`.toLowerCase().includes(q))
      : rows).slice(0, 6);
  }, [recent, subjectIds, query]);

  return (
    <div className="mx-auto max-w-7xl px-4 py-6 sm:px-6">
      {/* Search banner */}
      <section className="rounded-card bg-brand p-5 text-white sm:p-7">
        <h1 className="text-2xl font-semibold tracking-heading sm:text-[27px]">
          Find a subject or past paper
        </h1>
        <p className="mt-1.5 max-w-2xl text-[13px] leading-6 text-blue-100">
          Browse KTU supplementary question papers, scan extracted questions, and open
          concise exam-ready answers.
        </p>

        <div className="mt-5 flex flex-col gap-3 lg:flex-row lg:items-center">
          <div className="relative lg:w-[58%]">
            <Search className="pointer-events-none absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-ink-muted" />
            <input
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Search by code (CST362), subject, or session (Dec 2025)"
              aria-label="Search subjects and papers"
              className="h-10 w-full rounded-md border border-transparent bg-white pl-9 pr-3 text-[13px] text-ink placeholder:text-ink-muted focus:border-brand focus:outline-none focus:ring-2 focus:ring-white/50"
            />
          </div>
          <div className="flex flex-1 flex-wrap items-center gap-2">
            <div className="flex items-center gap-1 rounded-full bg-white/10 p-0.5" role="group" aria-label="Scheme">
              {schemes.map((s) => (
                <Pill key={s.id} active={schemeId === s.id} onClick={() => setSchemeId(s.id)}>
                  {s.code}
                </Pill>
              ))}
            </div>
            <div className="flex items-center gap-1 overflow-x-auto rounded-full bg-white/10 p-0.5 no-scrollbar" role="group" aria-label="Semester">
              {SEMESTERS.map((n) => (
                <Pill key={n} active={semester === n} onClick={() => setSemester(semester === n ? null : n)}>
                  S{n}
                </Pill>
              ))}
              <Pill active={semester === null} onClick={() => setSemester(null)}>All</Pill>
            </div>
            <select
              value={branchId ?? ""}
              onChange={(e) => setBranchId(Number(e.target.value))}
              aria-label="Branch"
              className="h-7 rounded-full border border-white/25 bg-white/10 px-2.5 text-[11px] text-white focus:outline-none focus:ring-2 focus:ring-white/50 [&>option]:text-ink"
            >
              {branches.map((b) => <option key={b.id} value={b.id}>{b.name}</option>)}
            </select>
          </div>
        </div>
      </section>

      {/* Section header */}
      <div className="mt-6 flex flex-wrap items-end justify-between gap-2">
        <h2 className="text-lg font-semibold tracking-heading text-ink">
          {semester ? `S${semester} ` : "All semesters "}{branch?.name || "Subjects"}
        </h2>
        <p className="text-[12px] text-ink-muted">
          {filteredSubjects.length} subjects · {totalPapers} papers
          {scheme ? ` · ${scheme.code} scheme` : ""}
        </p>
      </div>

      {/* Subject grid */}
      {loading ? (
        <div className="mt-4 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {Array.from({ length: 6 }).map((_, i) => (
            <div key={i} className="h-[180px] animate-pulse rounded-card border border-line bg-white" />
          ))}
        </div>
      ) : filteredSubjects.length === 0 ? (
        <div className="mt-4 rounded-card border border-dashed border-line bg-white p-10 text-center text-sm text-ink-secondary">
          No subjects match. Try another scheme, branch or semester.
        </div>
      ) : (
        <div className="mt-4 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {filteredSubjects.map((s) => {
            const href = s.latest_paper_id
              ? `/subjects/${s.id}/papers/${s.latest_paper_id}`
              : `/subjects/${s.id}`;
            return (
              <Link key={s.id} href={href}
                className="group flex min-h-[176px] flex-col rounded-card border border-line bg-white p-5 no-underline transition-colors duration-150 hover:border-brand/50 hover:bg-brand-info/40">
                <div className="flex items-center justify-between gap-2">
                  <span className="rounded bg-brand-info px-1.5 py-0.5 text-[11px] font-semibold text-brand">
                    {s.code}
                  </span>
                  <span className="text-[11px] text-ink-muted">
                    {s.latest_exam ? `Latest: ${s.latest_exam}` : "No papers yet"}
                  </span>
                </div>
                <h3 className="mt-2.5 text-[16px] font-semibold leading-snug text-ink group-hover:text-brand">
                  {s.name}
                </h3>
                <p className="mt-1 text-[12px] text-ink-secondary">
                  {s.supplementary_paper_count} supplementary papers · {s.question_count} questions
                </p>
                <div className="mt-auto flex items-center justify-between gap-2 border-t border-line-subtle pt-3 text-[11px]">
                  <span className="truncate text-ink-muted">
                    {(s.recent_sessions || []).join(" · ") || "No sessions indexed"}
                  </span>
                  <span className="shrink-0 font-medium text-link">Open papers →</span>
                </div>
              </Link>
            );
          })}
        </div>
      )}

      {/* Recent papers */}
      <section id="recent-papers" className="mt-8 scroll-mt-24">
        <div className="flex flex-wrap items-end justify-between gap-2">
          <h2 className="text-lg font-semibold tracking-heading text-ink">Recent supplementary papers</h2>
          <span className="text-[12px] text-ink-muted">Direct jump to question list</span>
        </div>
        <div className="mt-3 overflow-x-auto rounded-card border border-line bg-white">
          <table className="w-full min-w-[720px] text-left text-[13px]">
            <thead className="bg-tablehead text-[11px] uppercase tracking-wide text-ink-muted">
              <tr>
                <th className="px-4 py-2.5 font-medium">Code</th>
                <th className="px-4 py-2.5 font-medium">Paper</th>
                <th className="px-4 py-2.5 font-medium">Format</th>
                <th className="px-4 py-2.5 text-right font-medium">Action</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-line-subtle">
              {recentRows.map((r) => (
                <tr key={r.paper_id} className="transition-colors hover:bg-canvas">
                  <td className="whitespace-nowrap px-4 py-3 font-medium text-brand">{r.subject_code}</td>
                  <td className="px-4 py-3">
                    <span className="text-ink">
                      {r.exam_month} {r.exam_year} {r.exam_type} — {r.subject_name}
                    </span>
                  </td>
                  <td className="whitespace-nowrap px-4 py-3 text-[12px] text-ink-muted">
                    {r.question_count} Q · {r.max_marks ? `${r.max_marks} marks` : "marks n/a"} · {r.duration_minutes ? `${r.duration_minutes / 60}h` : "duration n/a"}
                  </td>
                  <td className="whitespace-nowrap px-4 py-3 text-right">
                    <Link href={`/subjects/${r.subject_id}/papers/${r.paper_id}`}
                      className="inline-flex items-center gap-1 text-[12px] font-medium text-link hover:underline">
                      <FileText className="h-3.5 w-3.5" /> Scan questions <ArrowRight className="h-3 w-3" />
                    </Link>
                  </td>
                </tr>
              ))}
              {recentRows.length === 0 && (
                <tr><td colSpan={4} className="px-4 py-8 text-center text-ink-muted">No recent papers available.</td></tr>
              )}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}
