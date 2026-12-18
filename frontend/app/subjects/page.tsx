"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { AlertCircle, ArrowRight, FileText, Loader2, RefreshCw, Search } from "lucide-react";
import { api } from "@/lib/api";
import { useAuth } from "@/components/providers";
import type { Branch, RecentPaper, Scheme, SubjectSummary } from "@/lib/types";
import { cn } from "@/components/ui";

const SEMESTERS = [1, 2, 3, 4, 5, 6, 7, 8];
const STORAGE_KEY = "supplyprep-finder-context";

function Pill({ active, disabled, children, onClick }: {
  active: boolean; disabled?: boolean; children: React.ReactNode; onClick: () => void;
}) {
  return (
    <button onClick={onClick} disabled={disabled}
      className={cn(
        "whitespace-nowrap rounded-full px-2.5 py-1 text-[11px] font-medium transition-colors duration-150 disabled:cursor-not-allowed disabled:opacity-40",
        active ? "bg-white text-brand shadow-sm" : "bg-white/15 text-blue-100 hover:bg-white/25"
      )}>
      {children}
    </button>
  );
}

function ControlLabel({ step, children }: { step: number; children: React.ReactNode }) {
  return (
    <span className="flex items-center gap-1.5 text-[10px] font-semibold uppercase tracking-wide text-blue-100">
      <span className="flex h-4 w-4 items-center justify-center rounded-full bg-white/20 text-[9px]">{step}</span>
      {children}
    </span>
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
  const [semester, setSemester] = useState<number | null>(null);
  const [query, setQuery] = useState("");
  const [subjectsLoading, setSubjectsLoading] = useState(false);
  const [catalogError, setCatalogError] = useState<string | null>(null);
  const [subjectsError, setSubjectsError] = useState<string | null>(null);
  const [recentError, setRecentError] = useState<string | null>(null);
  const requestSeq = useRef(0);
  const restored = useRef(false);

  const loadCatalog = useCallback(() => {
    setCatalogError(null);
    api<Scheme[]>("/api/catalog/schemes")
      .then(setSchemes)
      .catch((e) => setCatalogError(e.message || "Cannot reach the API"));
    api<RecentPaper[]>("/api/papers/recent?limit=24")
      .then((rows) => { setRecent(rows); setRecentError(null); })
      .catch((e) => setRecentError(e.message || "Cannot reach the API"));
  }, []);

  useEffect(() => { loadCatalog(); }, [loadCatalog]);

  // Restore a previously validated browsing context (guest or signed-in).
  useEffect(() => {
    if (restored.current || schemes.length === 0) return;
    restored.current = true;
    if (user?.preferred_scheme_id) {
      setSchemeId(user.preferred_scheme_id);
      if (user.preferred_branch_id) setBranchId(user.preferred_branch_id);
      if (user.preferred_semester) setSemester(user.preferred_semester);
      return;
    }
    try {
      const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "null");
      if (saved && schemes.some((s: Scheme) => s.id === saved.schemeId)) {
        setSchemeId(saved.schemeId);
        if (typeof saved.branchId === "number") setBranchId(saved.branchId);
        if (typeof saved.semester === "number") setSemester(saved.semester);
      }
    } catch { /* ignore invalid stored context */ }
  }, [schemes, user]);

  useEffect(() => {
    if (!schemeId) { setBranches([]); return; }
    api<Branch[]>(`/api/catalog/branches?scheme_id=${schemeId}`)
      .then((list) => {
        setBranches(list);
        // invalidate a restored branch that does not belong to this scheme
        setBranchId((cur) => (cur && list.some((b) => b.id === cur) ? cur : null));
      })
      .catch(() => { setBranches([]); setCatalogError("Could not load branches"); });
  }, [schemeId]);

  useEffect(() => {
    if (!schemeId || !branchId || !semester) { setSubjects([]); return; }
    const seq = ++requestSeq.current;
    setSubjectsLoading(true);
    setSubjectsError(null);
    const qs = new URLSearchParams({
      scheme_id: String(schemeId), branch_id: String(branchId), semester: String(semester),
    });
    api<SubjectSummary[]>(`/api/catalog/subjects?${qs}`)
      .then((list) => { if (seq === requestSeq.current) setSubjects(list); })
      .catch((e) => { if (seq === requestSeq.current) { setSubjects([]); setSubjectsError(e.message || "Could not load subjects"); } })
      .finally(() => { if (seq === requestSeq.current) setSubjectsLoading(false); });
  }, [schemeId, branchId, semester]);

  useEffect(() => {
    if (schemeId && branchId && semester) {
      localStorage.setItem(STORAGE_KEY, JSON.stringify({ schemeId, branchId, semester }));
      const schemeCode = schemes.find((s) => s.id === schemeId)?.code;
      window.dispatchEvent(new CustomEvent("supplyprep-context", {
        detail: { schemeCode, semester },
      }));
    }
  }, [schemeId, branchId, semester, schemes]);

  const chooseScheme = (id: number) => {
    setSchemeId(id); setBranchId(null); setSemester(null); setSubjects([]);
  };
  const chooseBranch = (id: number) => {
    setBranchId(id); setSemester(null); setSubjects([]);
  };

  const branch = branches.find((b) => b.id === branchId);
  const complete = Boolean(schemeId && branchId && semester);
  const totalPapers = subjects.reduce((sum, s) => sum + s.paper_count, 0);

  const filteredSubjects = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) return subjects;
    return subjects.filter((s) =>
      `${s.code} ${s.name} ${(s.recent_sessions || []).join(" ")}`.toLowerCase().includes(q));
  }, [subjects, query]);

  const recentRows = useMemo(() => {
    const q = query.trim().toLowerCase();
    return (q
      ? recent.filter((r) => `${r.subject_code} ${r.subject_name} ${r.exam_month} ${r.exam_year}`.toLowerCase().includes(q))
      : recent).slice(0, 8);
  }, [recent, query]);

  return (
    <div className="mx-auto max-w-7xl px-4 py-6 sm:px-6">
      {/* Search banner */}
      <section className="rounded-card bg-brand p-5 sm:p-7">
        <h1 className="text-[26px] font-semibold leading-[1.2] tracking-heading text-white sm:text-[28px]">
          Find a subject or past paper
        </h1>
        <p className="mt-1.5 max-w-2xl text-[13px] leading-6 text-[#DBEAFE]">
          Browse KTU supplementary question papers, scan extracted questions, and open
          concise exam-ready answers.
        </p>

        <div className="mt-5 space-y-3">
          {/* Step 1 + 2 + 3 controls */}
          <div className="flex flex-col gap-3 lg:flex-row lg:items-end">
            <div className="min-w-0 flex-1">
              <ControlLabel step={1}>Scheme</ControlLabel>
              <div className="mt-1.5 flex items-center gap-1 rounded-full bg-white/10 p-0.5" role="group" aria-label="Select scheme">
                {schemes.map((s) => (
                  <Pill key={s.id} active={schemeId === s.id} onClick={() => chooseScheme(s.id)}>
                    {s.code}
                  </Pill>
                ))}
                {schemes.length === 0 && <span className="px-2 py-1 text-[11px] text-blue-100">Loading schemes…</span>}
              </div>
            </div>

            <div className="min-w-0 lg:w-[300px]">
              <ControlLabel step={2}>Branch</ControlLabel>
              <select
                value={branchId ?? ""}
                disabled={!schemeId}
                onChange={(e) => chooseBranch(Number(e.target.value))}
                aria-label="Select engineering branch"
                className="mt-1.5 h-8 w-full rounded-md border border-white/25 bg-white/10 px-2.5 text-[12px] text-white disabled:cursor-not-allowed disabled:opacity-45 focus:outline-none focus:ring-2 focus:ring-white/50 [&>option]:text-ink"
              >
                <option value="">{schemeId ? "Select branch" : "Select a scheme first"}</option>
                {branches.map((b) => (
                  <option key={b.id} value={b.id}>
                    {b.name} ({b.code.toUpperCase()})
                  </option>
                ))}
              </select>
            </div>

            <div className="min-w-0 lg:flex-1">
              <ControlLabel step={3}>Semester</ControlLabel>
              <div className="mt-1.5 flex items-center gap-1 overflow-x-auto rounded-full bg-white/10 p-0.5 no-scrollbar" role="group" aria-label="Select semester">
                {SEMESTERS.map((n) => (
                  <Pill key={n} active={semester === n} disabled={!branchId}
                    onClick={() => setSemester(semester === n ? null : n)}>
                    S{n}
                  </Pill>
                ))}
              </div>
            </div>
          </div>

          <div className="relative">
            <Search className="pointer-events-none absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-ink-muted" />
            <input
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              disabled={!complete}
              placeholder={complete
                ? "Search by code (CST362), subject, or session (Dec 2025)"
                : "Complete the academic selection above to search"}
              aria-label="Search subjects and papers"
              className="h-10 w-full rounded-md border border-transparent bg-white pl-9 pr-3 text-[13px] text-ink placeholder:text-ink-muted focus:border-brand focus:outline-none focus:ring-2 focus:ring-white/50 disabled:bg-white/70"
            />
          </div>
        </div>
      </section>

      {catalogError && (
        <div className="mt-4 flex items-center justify-between gap-3 rounded-card border border-line bg-warn-bg px-4 py-3 text-[12px] text-warn-text">
          <span className="flex items-center gap-2"><AlertCircle className="h-4 w-4" /> {catalogError}</span>
          <button onClick={loadCatalog} className="flex items-center gap-1 font-medium hover:underline">
            <RefreshCw className="h-3.5 w-3.5" /> Retry
          </button>
        </div>
      )}

      {/* Section header */}
      <div className="mt-6 flex flex-wrap items-end justify-between gap-2">
        <h2 className="text-lg font-semibold tracking-heading text-ink">
          {complete && branch && semester
            ? `S${semester} ${branch.name}`
            : "Subjects"}
        </h2>
        {complete && (
          <p className="text-[12px] text-ink-muted">
            {filteredSubjects.length} subjects · {totalPapers} papers
          </p>
        )}
      </div>

      {/* Subject grid */}
      {!complete ? (
        <div className="mt-4 rounded-card border border-dashed border-line bg-white px-6 py-12 text-center">
          <p className="text-sm text-ink-secondary">
            Select your scheme, branch and semester to explore your subjects and
            supplementary examination papers.
          </p>
          <p className="mt-1 text-[12px] text-ink-muted">
            {schemeId ? (branchId ? "Choose a semester." : "Choose a branch.") : "Choose a scheme to begin."}
          </p>
        </div>
      ) : subjectsLoading ? (
        <div className="mt-4 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {Array.from({ length: 6 }).map((_, i) => (
            <div key={i} className="h-[176px] animate-pulse rounded-card border border-line bg-white" />
          ))}
        </div>
      ) : subjectsError ? (
        <div className="mt-4 flex items-center justify-between gap-3 rounded-card border border-line bg-bad-bg px-4 py-4 text-[13px] text-bad-text">
          <span className="flex items-center gap-2"><AlertCircle className="h-4 w-4" /> Could not load subjects: {subjectsError}</span>
          <button onClick={() => setSemester((s) => s)} className="font-medium hover:underline">Retry</button>
        </div>
      ) : filteredSubjects.length === 0 ? (
        <div className="mt-4 rounded-card border border-dashed border-line bg-white p-10 text-center text-sm text-ink-secondary">
          No subjects are available for this exact curriculum combination.
          Try another semester or branch.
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
                  {s.supplementary_paper_count > 0
                    ? `${s.supplementary_paper_count} supplementary papers · ${s.question_count} questions`
                    : "Supplementary papers not collected yet"}
                </p>
                <div className="mt-auto flex items-center justify-between gap-2 border-t border-line-subtle pt-3 text-[11px]">
                  <span className="truncate text-ink-muted">
                    {(s.recent_sessions || []).join(" · ") || "Official curriculum subject"}
                  </span>
                  <span className="shrink-0 font-medium text-link">
                    {s.latest_paper_id ? "Open papers →" : "Open subject →"}
                  </span>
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
          {recentError ? (
            <div className="flex items-center justify-between gap-3 px-4 py-6 text-[13px] text-bad-text">
              <span className="flex items-center gap-2"><AlertCircle className="h-4 w-4" /> Could not load recent papers: {recentError}</span>
              <button onClick={loadCatalog} className="font-medium hover:underline">Retry</button>
            </div>
          ) : (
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
                    <td className="px-4 py-3 text-ink">
                      {r.exam_month} {r.exam_year} {r.exam_type} — {r.subject_name}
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
                  <tr><td colSpan={4} className="px-4 py-8 text-center text-ink-muted">
                    {recent.length === 0 ? "No examination papers are stored yet." : "No recent papers match your search."}
                  </td></tr>
                )}
              </tbody>
            </table>
          )}
        </div>
      </section>
    </div>
  );
}
