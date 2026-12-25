"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { ArrowRight, Check, GraduationCap, Search } from "lucide-react";
import { api } from "@/lib/api";
import { useAuth } from "@/components/providers";
import { Badge, Button, EmptyState, LoadingBlock } from "@/components/ui";
import type { SubjectSummary } from "@/lib/types";

export default function SupplySubjectsPage() {
  const router = useRouter();
  const { user, loading } = useAuth();
  const [subjects, setSubjects] = useState<SubjectSummary[]>([]);
  const [selected, setSelected] = useState<number[]>([]);
  const [semesterFilter, setSemesterFilter] = useState<number | null>(null);
  const [search, setSearch] = useState("");
  const [subjectsLoading, setSubjectsLoading] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!loading && !user) router.replace("/login");
  }, [loading, user, router]);

  useEffect(() => {
    if (!user?.preferred_scheme_id || !user?.preferred_branch_id) return;
    setSubjectsLoading(true);
    api<SubjectSummary[]>(
      `/api/catalog/subjects?scheme_id=${user.preferred_scheme_id}&branch_id=${user.preferred_branch_id}`
    ).then(setSubjects)
      .catch((e) => setError(e.message || "Could not load subjects"))
      .finally(() => setSubjectsLoading(false));
    api<{ id: number }[]>("/api/me/subjects")
      .then((rows) => setSelected(rows.map((row) => row.id)))
      .catch(() => {});
  }, [user]);

  const semesters = useMemo(
    () => Array.from(new Set(subjects.map((s) => s.semester).filter((n): n is number => n != null))).sort((a, b) => a - b),
    [subjects]
  );
  const visibleSubjects = useMemo(() => {
    const q = search.trim().toLowerCase();
    return subjects.filter((s) => {
      if (semesterFilter && s.semester !== semesterFilter) return false;
      if (q && !`${s.code} ${s.name}`.toLowerCase().includes(q)) return false;
      return true;
    });
  }, [subjects, semesterFilter, search]);

  const save = async () => {
    setBusy(true);
    setError(null);
    try {
      await api("/api/me/subjects", { method: "PUT", json: { subject_ids: selected } });
      router.push("/dashboard?scope=backlog");
    } catch (e) {
      setError(e instanceof Error ? e.message : "Could not save supply subjects");
    } finally {
      setBusy(false);
    }
  };

  if (loading) return <div className="mx-auto min-w-0 max-w-4xl px-3 py-16"><LoadingBlock /></div>;
  if (!user) return null;

  if (!user.preferred_scheme_id || !user.preferred_branch_id) {
    return (
      <div className="mx-auto min-w-0 max-w-3xl px-3 py-12">
        <EmptyState
          icon={<GraduationCap className="h-8 w-8" />}
          title="Complete your profile first"
          description="Choose your scheme and branch so we can list your supply subjects."
          action={<Link href="/onboarding"><Button size="sm">Open profile setup <ArrowRight className="h-3.5 w-3.5" /></Button></Link>}
        />
      </div>
    );
  }

  return (
    <div className="mx-auto min-w-0 max-w-4xl px-3 py-8 sm:px-6">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1 className="text-2xl font-bold tracking-heading text-ink">Supply subjects</h1>
          <p className="mt-1 text-[13px] text-ink-secondary">
            Choose the subjects you are clearing in supplementary exams. You can update this anytime.
          </p>
        </div>
        <Button size="sm" loading={busy} onClick={() => void save()}>
          Save selection <ArrowRight className="h-3.5 w-3.5" />
        </Button>
      </div>

      <div className="mt-5 rounded-card border border-line bg-paper p-5 sm:p-6">
        <div className="flex flex-col gap-2 sm:flex-row sm:items-center">
          <div className="relative flex-1">
            <Search className="pointer-events-none absolute left-2.5 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-ink-muted" />
            <input value={search} onChange={(e) => setSearch(e.target.value)}
              placeholder="Search subject name or code…"
              aria-label="Search subjects"
              className="h-9 w-full rounded-md border border-line bg-surface pl-8 pr-2.5 text-[12px] focus:border-brand focus:bg-paper focus:outline-none" />
          </div>
          <div className="flex items-center gap-1 overflow-x-auto no-scrollbar" role="group" aria-label="Semester filter">
            <button onClick={() => setSemesterFilter(null)}
              className={`rounded-full px-2.5 py-1 text-[12px] font-medium ${semesterFilter === null ? "bg-brand text-white" : "bg-surface text-ink-secondary"}`}>
              All
            </button>
            {semesters.map((n) => (
              <button key={n} onClick={() => setSemesterFilter(n)}
                className={`rounded-full px-2.5 py-1 text-[12px] font-medium ${semesterFilter === n ? "bg-brand text-white" : "bg-surface text-ink-secondary"}`}>
                S{n}
              </button>
            ))}
          </div>
        </div>

        {error && <p className="mt-3 text-[12px] text-bad-text">{error}</p>}

        {subjectsLoading ? <div className="mt-4"><LoadingBlock /></div> : (
          <div className="mt-3 max-h-[520px] space-y-1.5 overflow-y-auto pr-1">
            {visibleSubjects.map((s) => {
              const isSelected = selected.includes(s.id);
              return (
                <button key={s.id}
                  onClick={() => setSelected((cur) => isSelected ? cur.filter((id) => id !== s.id) : [...cur, s.id])}
                  aria-pressed={isSelected}
                  className={`flex w-full items-center justify-between gap-3 rounded-md border px-3 py-2 text-left transition-colors ${isSelected ? "border-brand bg-brand-info" : "border-line bg-paper hover:border-line-strong"}`}>
                  <span className="min-w-0">
                    <span className="flex flex-wrap items-center gap-1.5">
                      <span className="text-[12px] font-semibold text-ink">{s.code}</span>
                      <span className="truncate text-[12px] text-ink-body">{s.name}</span>
                      {s.semester && <Badge>S{s.semester}</Badge>}
                    </span>
                    <span className="mt-0.5 block text-[11px] text-ink-muted">
                      {s.supplementary_paper_count} supplementary papers · {s.question_count} questions
                      {(s.note_count ?? 0) > 0 && ` · ${s.note_count} notes`}
                    </span>
                  </span>
                  <span className={`flex h-5 w-5 shrink-0 items-center justify-center rounded border ${isSelected ? "border-brand bg-brand text-white" : "border-line-strong"}`}>
                    {isSelected && <Check className="h-3 w-3" />}
                  </span>
                </button>
              );
            })}
            {visibleSubjects.length === 0 && (
              <EmptyState title="No subjects match" description="Try a different semester filter or search." />
            )}
          </div>
        )}

        <div className="mt-4 flex items-center justify-between border-t border-line-subtle pt-4">
          <span className="text-[12px] text-ink-muted">{selected.length} selected</span>
          <div className="flex items-center gap-2">
            <Link href="/dashboard"><Button size="sm" variant="ghost">Skip for now</Button></Link>
            <Button size="sm" loading={busy} onClick={() => void save()}>
              Save selection <ArrowRight className="h-3.5 w-3.5" />
            </Button>
          </div>
        </div>
      </div>
    </div>
  );
}
