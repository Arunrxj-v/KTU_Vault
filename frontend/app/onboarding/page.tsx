"use client";

import { useEffect, useMemo, useState } from "react";
import { useRouter } from "next/navigation";
import {
  ArrowLeft, ArrowRight, Check, CheckCircle2, GraduationCap, Layers, Search, UserRound,
} from "lucide-react";
import { api } from "@/lib/api";
import { useAuth } from "@/components/providers";
import { Badge, Button, EmptyState, LoadingBlock, cn } from "@/components/ui";
import type { Branch, Scheme, SubjectSummary } from "@/lib/types";

const STEPS = [
  { key: "scheme", label: "Scheme", icon: Layers },
  { key: "branch", label: "Branch", icon: GraduationCap },
  { key: "subjects", label: "Backlog subjects", icon: UserRound },
] as const;

type StepKey = (typeof STEPS)[number]["key"];

export default function OnboardingPage() {
  const router = useRouter();
  const { user, loading, refresh } = useAuth();
  const [step, setStep] = useState<StepKey>("scheme");
  const [schemes, setSchemes] = useState<Scheme[]>([]);
  const [branches, setBranches] = useState<Branch[]>([]);
  const [subjects, setSubjects] = useState<SubjectSummary[]>([]);
  const [scheme, setScheme] = useState<Scheme | null>(null);
  const [branch, setBranch] = useState<Branch | null>(null);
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
    if (user?.onboarding_completed) router.replace("/dashboard");
  }, [user, router]);

  useEffect(() => {
    api<Scheme[]>("/api/catalog/schemes").then(setSchemes)
      .catch((e) => setError(e.message || "Could not load schemes"));
  }, []);

  useEffect(() => {
    if (!scheme) { setBranches([]); return; }
    api<Branch[]>(`/api/catalog/branches?scheme_id=${scheme.id}`)
      .then(setBranches)
      .catch((e) => setError(e.message || "Could not load branches"));
  }, [scheme]);

  useEffect(() => {
    if (!scheme || !branch) return;
    setSubjectsLoading(true);
    api<SubjectSummary[]>(`/api/catalog/subjects?scheme_id=${scheme.id}&branch_id=${branch.id}`)
      .then(setSubjects)
      .catch((e) => setError(e.message || "Could not load subjects"))
      .finally(() => setSubjectsLoading(false));
  }, [scheme, branch]);

  const chooseScheme = (s: Scheme) => {
    setScheme(s);
    setBranch(null);          // cascade reset
    setSubjects([]);
    setSelected([]);
    setSemesterFilter(null);
  };
  const chooseBranch = (b: Branch) => {
    setBranch(b);
    setSelected([]);
    setSemesterFilter(null);
  };

  const stepIndex = STEPS.findIndex((s) => s.key === step);
  const canContinue = step === "scheme" ? !!scheme : step === "branch" ? !!branch : selected.length > 0;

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

  const finish = async () => {
    if (!scheme || !branch) return;
    setBusy(true);
    setError(null);
    try {
      await api(`/api/me/onboarding?scheme_id=${scheme.id}&branch_id=${branch.id}`, { method: "PUT" });
      await api("/api/me/subjects", { method: "PUT", json: { subject_ids: selected } });
      await refresh();
      router.push("/dashboard");
    } catch (e) {
      setError(e instanceof Error ? e.message : "Could not complete setup");
    } finally {
      setBusy(false);
    }
  };

  if (loading) return <div className="mx-auto max-w-4xl px-4 py-16"><LoadingBlock /></div>;

  return (
    <div className="mx-auto max-w-4xl px-4 py-10 sm:px-6">
      <div className="flex items-center gap-3">
        <span className="flex h-9 w-9 items-center justify-center rounded-md bg-brand text-white">
          <GraduationCap className="h-4 w-4" />
        </span>
        <div>
          <p className="text-[12px] text-ink-muted">Welcome{user ? `, ${user.name}` : ""}</p>
          <h1 className="text-xl font-bold tracking-heading text-ink sm:text-2xl">
            Set up your backlog preparation
          </h1>
        </div>
      </div>

      {/* Progress */}
      <div className="mt-6 flex items-center gap-1">
        {STEPS.map((s, i) => {
          const done = i < stepIndex;
          const active = i === stepIndex;
          return (
            <div key={s.key} className="flex items-center">
              <span className={cn(
                "flex items-center gap-1.5 rounded-full px-3 py-1.5 text-[11px] font-medium",
                active && "bg-brand text-white",
                done && "bg-okay-bg text-okay-text",
                !active && !done && "text-ink-muted"
              )}>
                {done ? <Check className="h-3 w-3" /> : <s.icon className="h-3 w-3" />} {s.label}
              </span>
              {i < STEPS.length - 1 && <span className="mx-1 h-px w-5 bg-line" />}
            </div>
          );
        })}
      </div>

      <div className="mt-5 rounded-card border border-line bg-paper p-5 sm:p-6">
        {step === "scheme" && (
          <>
            <h2 className="text-[17px] font-semibold text-ink">Which academic scheme are you studying under?</h2>
            <p className="mt-1 text-[12px] text-ink-secondary">
              Select your KTU curriculum scheme to find the correct subjects and supplementary
              examination resources.
            </p>
            <div className="mt-4 grid gap-3 sm:grid-cols-3">
              {schemes.map((s) => (
                <button key={s.id} onClick={() => chooseScheme(s)} aria-pressed={scheme?.id === s.id}
                  className={cn(
                    "rounded-card border p-4 text-left transition-colors",
                    scheme?.id === s.id
                      ? "border-brand bg-brand-info ring-2 ring-brand/20"
                      : "border-line bg-paper hover:border-line-strong"
                  )}>
                  <div className="flex items-center justify-between">
                    <span className="text-xl font-bold text-brand">{s.code}</span>
                    {scheme?.id === s.id && <CheckCircle2 className="h-4 w-4 text-brand" />}
                  </div>
                  <p className="mt-1 text-[13px] font-semibold text-ink">{s.name}</p>
                  <p className="mt-1 text-[11px] leading-5 text-ink-muted">{s.subject_count} subjects indexed</p>
                </button>
              ))}
              {schemes.length === 0 && <div className="sm:col-span-3"><LoadingBlock /></div>}
            </div>
          </>
        )}

        {step === "branch" && (
          <>
            <h2 className="text-[17px] font-semibold text-ink">Select your engineering branch</h2>
            <p className="mt-1 text-[12px] text-ink-secondary">
              We will use your branch to find the subjects belonging to your curriculum.
            </p>
            <div className="mt-4 grid gap-2 sm:grid-cols-2">
              {branches.map((b) => (
                <button key={b.id} onClick={() => chooseBranch(b)} aria-pressed={branch?.id === b.id}
                  className={cn(
                    "flex items-center justify-between rounded-card border px-4 py-3 text-left transition-colors",
                    branch?.id === b.id
                      ? "border-brand bg-brand-info ring-2 ring-brand/20"
                      : "border-line bg-paper hover:border-line-strong"
                  )}>
                  <span>
                    <span className="block text-[13px] font-medium text-ink">{b.name}</span>
                    <span className="text-[11px] uppercase text-ink-muted">{b.code}</span>
                  </span>
                  {branch?.id === b.id && <CheckCircle2 className="h-4 w-4 text-brand" />}
                </button>
              ))}
              {branches.length === 0 && (
                <div className="sm:col-span-2">
                  <EmptyState title="No branches verified for this scheme yet"
                    description="Choose a scheme with curriculum data loaded." />
                </div>
              )}
            </div>
          </>
        )}

        {step === "subjects" && (
          <>
            <h2 className="text-[17px] font-semibold text-ink">Select your backlog subjects</h2>
            <p className="mt-1 text-[12px] text-ink-secondary">
              Choose the subjects you need to clear. You can select subjects from multiple
              semesters and update your selection anytime.
            </p>

            <div className="mt-3 flex flex-col gap-2 sm:flex-row sm:items-center">
              <div className="relative flex-1">
                <Search className="pointer-events-none absolute left-2.5 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-ink-muted" />
                <input value={search} onChange={(e) => setSearch(e.target.value)}
                  placeholder="Search subject name or code…"
                  aria-label="Search subjects"
                  className="h-8 w-full rounded-md border border-line bg-surface pl-8 pr-2.5 text-[12px] focus:border-brand focus:bg-paper focus:outline-none" />
              </div>
              <div className="flex items-center gap-1 overflow-x-auto no-scrollbar" role="group" aria-label="Semester filter">
                <button onClick={() => setSemesterFilter(null)}
                  className={cn("rounded-full px-2.5 py-1 text-[11px] font-medium",
                    semesterFilter === null ? "bg-brand text-white" : "bg-surface text-ink-secondary")}>
                  All
                </button>
                {semesters.map((n) => (
                  <button key={n} onClick={() => setSemesterFilter(n)}
                    className={cn("rounded-full px-2.5 py-1 text-[11px] font-medium",
                      semesterFilter === n ? "bg-brand text-white" : "bg-surface text-ink-secondary")}>
                    S{n}
                  </button>
                ))}
              </div>
            </div>

            {subjectsLoading ? <div className="mt-4"><LoadingBlock /></div> : (
              <div className="mt-3 max-h-[420px] space-y-1.5 overflow-y-auto pr-1">
                {visibleSubjects.map((s) => {
                  const isSelected = selected.includes(s.id);
                  return (
                    <button key={s.id}
                      onClick={() => setSelected((cur) => isSelected ? cur.filter((id) => id !== s.id) : [...cur, s.id])}
                      aria-pressed={isSelected}
                      className={cn(
                        "flex w-full items-center justify-between gap-3 rounded-md border px-3 py-2 text-left transition-colors",
                        isSelected ? "border-brand bg-brand-info" : "border-line bg-paper hover:border-line-strong"
                      )}>
                      <span className="min-w-0">
                        <span className="flex flex-wrap items-center gap-1.5">
                          <span className="text-[12px] font-semibold text-ink">{s.code}</span>
                          <span className="truncate text-[12px] text-ink-body">{s.name}</span>
                          {s.semester && <Badge>S{s.semester}</Badge>}
                        </span>
                        <span className="mt-0.5 block text-[10px] text-ink-muted">
                          {s.supplementary_paper_count} supplementary papers · {s.question_count} questions
                          {s.supplementary_paper_count === 0 && " · papers not collected yet"}
                        </span>
                      </span>
                      <span className={cn(
                        "flex h-5 w-5 shrink-0 items-center justify-center rounded border",
                        isSelected ? "border-brand bg-brand text-white" : "border-line-strong"
                      )}>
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
          </>
        )}

        {error && <p className="mt-3 text-[12px] text-bad-text">{error}</p>}

        <div className="mt-5 flex items-center justify-between border-t border-line-subtle pt-4">
          <Button variant="ghost" disabled={stepIndex === 0}
            onClick={() => setStep(STEPS[Math.max(0, stepIndex - 1)].key)}>
            <ArrowLeft className="h-4 w-4" /> Back
          </Button>
          <div className="flex items-center gap-3">
            {step === "subjects" && (
              <span className="text-[11px] text-ink-muted">{selected.length} selected</span>
            )}
            {step !== "subjects" ? (
              <Button disabled={!canContinue} onClick={() => setStep(STEPS[stepIndex + 1].key)}>
                Continue <ArrowRight className="h-4 w-4" />
              </Button>
            ) : (
              <Button disabled={!canContinue} loading={busy} onClick={() => void finish()}>
                Complete setup <ArrowRight className="h-4 w-4" />
              </Button>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
