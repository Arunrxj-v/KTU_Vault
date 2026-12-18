"use client";

import { useEffect, useMemo, useState } from "react";
import { useRouter } from "next/navigation";
import {
  ArrowLeft, ArrowRight, BookOpen, Check, CheckCircle2, GraduationCap, Layers,
  School, UserRound,
} from "lucide-react";
import { api } from "@/lib/api";
import { useAuth } from "@/components/providers";
import { Badge, Button, Card, EmptyState, LoadingBlock, cn } from "@/components/ui";
import type { Branch, Scheme, Semester, SubjectSummary } from "@/lib/types";

const steps = [
  { key: "scheme", label: "Scheme", icon: Layers },
  { key: "branch", label: "Branch", icon: School },
  { key: "semester", label: "Semester", icon: GraduationCap },
  { key: "subjects", label: "Subjects", icon: BookOpen },
] as const;

type StepKey = (typeof steps)[number]["key"];

export default function OnboardingPage() {
  const router = useRouter();
  const { user, loading, refresh } = useAuth();
  const [step, setStep] = useState<StepKey>("scheme");
  const [schemes, setSchemes] = useState<Scheme[]>([]);
  const [branches, setBranches] = useState<Branch[]>([]);
  const [subjects, setSubjects] = useState<SubjectSummary[]>([]);
  const [scheme, setScheme] = useState<Scheme | null>(null);
  const [branch, setBranch] = useState<Branch | null>(null);
  const [semester, setSemester] = useState<number | null>(null);
  const [selected, setSelected] = useState<number[]>([]);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!loading && !user) router.replace("/login");
  }, [loading, user, router]);

  useEffect(() => {
    if (user?.onboarding_completed) router.replace("/dashboard");
  }, [user, router]);

  useEffect(() => {
    api<Scheme[]>("/api/catalog/schemes").then(setSchemes).catch(() => setError("Failed to load schemes"));
  }, []);

  useEffect(() => {
    if (!scheme) return;
    setBranches([]);
    api<Branch[]>(`/api/catalog/branches?scheme_id=${scheme.id}`)
      .then(setBranches)
      .catch(() => setError("Failed to load branches"));
  }, [scheme]);

  useEffect(() => {
    if (!scheme || !branch) return;
    const qs = new URLSearchParams({ scheme_id: String(scheme.id), branch_id: String(branch.id) });
    if (semester) qs.set("semester", String(semester));
    setSubjects([]);
    api<SubjectSummary[]>(`/api/catalog/subjects?${qs}`)
      .then(setSubjects)
      .catch(() => setError("Failed to load subjects"));
  }, [scheme, branch, semester]);

  const stepIndex = steps.findIndex((s) => s.key === step);
  const canContinue = useMemo(() => {
    if (step === "scheme") return !!scheme;
    if (step === "branch") return !!branch;
    if (step === "semester") return true;
    return selected.length > 0;
  }, [step, scheme, branch, selected]);

  const finish = async () => {
    if (!scheme || !branch) return;
    setBusy(true);
    setError(null);
    try {
      await api(`/api/me/onboarding?scheme_id=${scheme.id}&branch_id=${branch.id}${semester ? `&semester=${semester}` : ""}`, {
        method: "PUT",
      });
      await api("/api/me/subjects", { method: "PUT", json: { subject_ids: selected } });
      await refresh();
      router.push("/dashboard");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to save onboarding");
    } finally {
      setBusy(false);
    }
  };

  if (loading) return <div className="mx-auto max-w-4xl px-4 py-16"><LoadingBlock /></div>;

  return (
    <div className="mx-auto max-w-4xl px-4 py-10 sm:px-6 sm:py-14">
      <div className="flex items-center gap-2 text-sm text-slate-500">
        <UserRound className="h-4 w-4" /> Set up your preparation profile
      </div>
      <h1 className="mt-2 text-2xl font-bold tracking-tight sm:text-3xl">
        Let&apos;s find your backlog subjects
      </h1>
      <p className="mt-1 text-slate-500">
        Choose your KTU scheme, branch and semester. You can change these later.
      </p>

      <div className="mt-8 flex items-center gap-1 overflow-x-auto no-scrollbar">
        {steps.map((s, i) => {
          const done = i < stepIndex;
          const active = i === stepIndex;
          return (
            <div key={s.key} className="flex items-center">
              <button
                onClick={() => i <= stepIndex && setStep(s.key)}
                className={cn(
                  "flex items-center gap-2 rounded-full px-3 py-1.5 text-xs font-medium transition-colors",
                  active && "bg-indigo-600 text-white",
                  done && "bg-emerald-50 text-emerald-700 dark:bg-emerald-950 dark:text-emerald-300",
                  !active && !done && "text-slate-400"
                )}
              >
                {done ? <Check className="h-3.5 w-3.5" /> : <s.icon className="h-3.5 w-3.5" />}
                {s.label}
              </button>
              {i < steps.length - 1 && <div className="mx-1 h-px w-6 bg-slate-200 dark:bg-slate-700" />}
            </div>
          );
        })}
      </div>

      <div className="mt-6">
        {step === "scheme" && (
          <div className="grid gap-4 sm:grid-cols-3">
            {schemes.map((s) => (
              <button key={s.id} onClick={() => { setScheme(s); setBranch(null); setSemester(null); }}
                className={cn(
                  "rounded-xl border p-5 text-left transition-all hover:shadow-md",
                  scheme?.id === s.id
                    ? "border-indigo-500 bg-indigo-50/60 ring-2 ring-indigo-500/20 dark:bg-indigo-950/40"
                    : "border-slate-200 bg-white dark:border-slate-800 dark:bg-slate-900"
                )}>
                <div className="flex items-center justify-between">
                  <span className="text-2xl font-bold text-indigo-600 dark:text-indigo-400">{s.code}</span>
                  {scheme?.id === s.id && <CheckCircle2 className="h-5 w-5 text-indigo-600" />}
                </div>
                <p className="mt-2 font-semibold">{s.name}</p>
                <p className="mt-1 line-clamp-3 text-xs leading-5 text-slate-500">{s.description}</p>
                <p className="mt-3 text-[11px] text-slate-400">{s.subject_count} subjects indexed</p>
              </button>
            ))}
            {schemes.length === 0 && <div className="sm:col-span-3"><LoadingBlock /></div>}
          </div>
        )}

        {step === "branch" && (
          <div className="grid gap-3 sm:grid-cols-2">
            {branches.map((b) => (
              <button key={b.id} onClick={() => { setBranch(b); setSemester(null); }}
                className={cn(
                  "flex items-center justify-between rounded-xl border p-4 text-left transition-all",
                  branch?.id === b.id
                    ? "border-indigo-500 bg-indigo-50/60 ring-2 ring-indigo-500/20 dark:bg-indigo-950/40"
                    : "border-slate-200 bg-white hover:border-slate-300 dark:border-slate-800 dark:bg-slate-900"
                )}>
                <div>
                  <p className="font-medium">{b.name}</p>
                  <p className="text-xs uppercase text-slate-400">{b.code}</p>
                </div>
                {branch?.id === b.id && <CheckCircle2 className="h-5 w-5 text-indigo-600" />}
              </button>
            ))}
            {branches.length === 0 && (
              <div className="sm:col-span-2">
                <EmptyState title="No branches verified for this scheme yet"
                  description="Curriculum data is added from verified KTU documents. Try the 2019 scheme, which has the CSE curriculum loaded." />
              </div>
            )}
          </div>
        )}

        {step === "semester" && (
          <div>
            <div className="grid grid-cols-4 gap-3 sm:grid-cols-9">
              {[1, 2, 3, 4, 5, 6, 7, 8].map((n) => (
                <button key={n} onClick={() => setSemester(n)}
                  className={cn(
                    "rounded-xl border py-4 text-center font-semibold transition-all",
                    semester === n
                      ? "border-indigo-500 bg-indigo-50 text-indigo-700 ring-2 ring-indigo-500/20 dark:bg-indigo-950 dark:text-indigo-300"
                      : "border-slate-200 bg-white hover:border-slate-300 dark:border-slate-800 dark:bg-slate-900"
                  )}>
                  S{n}
                </button>
              ))}
              <button onClick={() => setSemester(null)}
                className={cn(
                  "col-span-4 rounded-xl border py-4 text-center text-sm font-medium sm:col-span-1",
                  semester === null
                    ? "border-indigo-500 bg-indigo-50 text-indigo-700 dark:bg-indigo-950 dark:text-indigo-300"
                    : "border-slate-200 bg-white dark:border-slate-800 dark:bg-slate-900"
                )}>
                All
              </button>
            </div>
            <p className="mt-3 text-xs text-slate-500">
              Choose the semester your backlog subject belongs to, or view all subjects.
            </p>
          </div>
        )}

        {step === "subjects" && (
          <div>
            <div className="mb-3 flex flex-wrap items-center gap-2 text-xs text-slate-500">
              <Badge tone="indigo">{scheme?.name}</Badge>
              <Badge>{branch?.name}</Badge>
              {semester && <Badge>S{semester}</Badge>}
              <span className="ml-auto">{selected.length} selected</span>
            </div>
            <div className="grid gap-3 sm:grid-cols-2">
              {subjects.map((s) => {
                const isSelected = selected.includes(s.id);
                return (
                  <button key={s.id}
                    onClick={() => setSelected((cur) => isSelected ? cur.filter((id) => id !== s.id) : [...cur, s.id])}
                    className={cn(
                      "rounded-xl border p-4 text-left transition-all",
                      isSelected
                        ? "border-indigo-500 bg-indigo-50/60 ring-2 ring-indigo-500/20 dark:bg-indigo-950/40"
                        : "border-slate-200 bg-white hover:border-slate-300 dark:border-slate-800 dark:bg-slate-900"
                    )}>
                    <div className="flex items-start justify-between gap-2">
                      <div>
                        <p className="text-sm font-semibold">{s.name}</p>
                        <p className="mt-0.5 text-xs text-slate-500">{s.code}{s.semester ? ` · S${s.semester}` : ""}</p>
                      </div>
                      <span className={cn(
                        "flex h-5 w-5 shrink-0 items-center justify-center rounded-full border",
                        isSelected ? "border-indigo-600 bg-indigo-600 text-white" : "border-slate-300 dark:border-slate-600"
                      )}>
                        {isSelected && <Check className="h-3 w-3" />}
                      </span>
                    </div>
                    <div className="mt-2 flex flex-wrap gap-1.5 text-[10px]">
                      <span className="rounded-full bg-slate-100 px-2 py-0.5 text-slate-600 dark:bg-slate-800 dark:text-slate-300">
                        {s.supplementary_paper_count} supplementary papers
                      </span>
                      <span className="rounded-full bg-slate-100 px-2 py-0.5 text-slate-600 dark:bg-slate-800 dark:text-slate-300">
                        {s.question_count} questions
                      </span>
                      {s.syllabus_available && (
                        <span className="rounded-full bg-emerald-50 px-2 py-0.5 text-emerald-700 dark:bg-emerald-950 dark:text-emerald-300">
                          syllabus
                        </span>
                      )}
                    </div>
                  </button>
                );
              })}
            </div>
            {subjects.length === 0 && (
              <EmptyState title="No subjects found"
                description="No verified curriculum mapping exists for this combination yet. Try a different semester or the 2019 scheme." />
            )}
          </div>
        )}
      </div>

      {error && <p className="mt-4 text-sm text-rose-600">{error}</p>}

      <div className="mt-8 flex items-center justify-between border-t border-slate-200 pt-5 dark:border-slate-800">
        <Button variant="ghost" disabled={stepIndex === 0}
          onClick={() => setStep(steps[Math.max(0, stepIndex - 1)].key)}>
          <ArrowLeft className="h-4 w-4" /> Back
        </Button>
        {step !== "subjects" ? (
          <Button disabled={!canContinue} onClick={() => setStep(steps[stepIndex + 1].key)}>
            Continue <ArrowRight className="h-4 w-4" />
          </Button>
        ) : (
          <Button disabled={!canContinue} loading={busy} onClick={() => void finish()}>
            Save & go to dashboard <ArrowRight className="h-4 w-4" />
          </Button>
        )}
      </div>
    </div>
  );
}
