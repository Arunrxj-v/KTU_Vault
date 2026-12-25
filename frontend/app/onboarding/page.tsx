"use client";

import { useEffect, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import {
  ArrowLeft, ArrowRight, Check, CheckCircle2, GraduationCap, Layers, UserRound,
} from "lucide-react";
import { api } from "@/lib/api";
import { useAuth } from "@/components/providers";
import { Button, LoadingBlock, cn } from "@/components/ui";
import type { Branch, Scheme } from "@/lib/types";

const STEPS = [
  { key: "scheme", label: "Scheme", icon: Layers },
  { key: "branch", label: "Branch", icon: GraduationCap },
  { key: "profile", label: "Profile", icon: UserRound },
] as const;

type StepKey = (typeof STEPS)[number]["key"];
const SEMESTERS = [1, 2, 3, 4, 5, 6, 7, 8];

export default function OnboardingPage() {
  const router = useRouter();
  const { user, loading, refresh } = useAuth();
  const [step, setStep] = useState<StepKey>("scheme");
  const [schemes, setSchemes] = useState<Scheme[]>([]);
  const [branches, setBranches] = useState<Branch[]>([]);
  const [scheme, setScheme] = useState<Scheme | null>(null);
  const [branch, setBranch] = useState<Branch | null>(null);
  const [semester, setSemester] = useState<number | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [pendingBranchId, setPendingBranchId] = useState<number | null>(null);
  const prefilled = useRef(false);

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
    if (!user || schemes.length === 0 || prefilled.current) return;
    prefilled.current = true;
    const savedScheme = schemes.find((s) => s.id === user.preferred_scheme_id);
    if (savedScheme) setScheme(savedScheme);
    if (user.preferred_semester) setSemester(user.preferred_semester);
    setPendingBranchId(user.preferred_branch_id ?? null);
  }, [user, schemes]);

  useEffect(() => {
    if (!pendingBranchId || branches.length === 0) return;
    const savedBranch = branches.find((b) => b.id === pendingBranchId);
    if (savedBranch) {
      setBranch(savedBranch);
      setStep("profile");
    }
    setPendingBranchId(null);
  }, [branches, pendingBranchId]);

  const chooseScheme = (value: Scheme) => {
    setScheme(value);
    setBranch(null);
    setSemester(null);
  };
  const chooseBranch = (value: Branch) => {
    setBranch(value);
    setSemester(null);
  };

  const stepIndex = STEPS.findIndex((s) => s.key === step);
  const canContinue = step === "scheme" ? !!scheme : step === "branch" ? !!branch : true;

  const finish = async () => {
    if (!scheme || !branch) return;
    setBusy(true);
    setError(null);
    try {
      const query = new URLSearchParams({
        scheme_id: String(scheme.id),
        branch_id: String(branch.id),
      });
      if (semester) query.set("semester", String(semester));
      await api(`/api/me/onboarding?${query.toString()}`, { method: "PUT" });
      await refresh();
      router.push("/dashboard");
    } catch (e) {
      setError(e instanceof Error ? e.message : "Could not complete setup");
    } finally {
      setBusy(false);
    }
  };

  if (loading) return <div className="mx-auto min-w-0 max-w-4xl px-3 py-16"><LoadingBlock /></div>;

  return (
    <div className="mx-auto min-w-0 max-w-4xl px-3 py-10 sm:px-6">
      <div className="flex items-center gap-3">
        <span className="flex h-9 w-9 items-center justify-center rounded-md bg-brand text-white">
          <GraduationCap className="h-4 w-4" />
        </span>
        <div>
          <p className="text-[12px] text-ink-muted">Welcome{user ? `, ${user.name}` : ""}</p>
          <h1 className="text-xl font-bold tracking-heading text-ink sm:text-2xl">
            Set up your profile
          </h1>
        </div>
      </div>

      <div className="mt-6 flex items-center gap-1">
        {STEPS.map((s, i) => {
          const done = i < stepIndex;
          const active = i === stepIndex;
          return (
            <div key={s.key} className="flex items-center">
              <span className={cn(
                "flex items-center gap-1.5 rounded-full px-3 py-1.5 text-[12px] font-medium",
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
              Select your KTU curriculum scheme so subjects and resources match your regulation.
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
                  <p className="mt-1 text-[12px] leading-5 text-ink-muted">{s.subject_count} subjects indexed</p>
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
              Your branch decides which subjects appear in your workspace.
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
                    <span className="text-[12px] uppercase text-ink-muted">{b.code}</span>
                  </span>
                  {branch?.id === b.id && <CheckCircle2 className="h-4 w-4 text-brand" />}
                </button>
              ))}
              {branches.length === 0 && (
                <div className="sm:col-span-2">
                  <p className="rounded-card border border-dashed border-line p-6 text-center text-sm text-ink-secondary">
                    No branches are verified for this scheme yet. Choose another scheme.
                  </p>
                </div>
              )}
            </div>
          </>
        )}

        {step === "profile" && (
          <>
            <h2 className="text-[17px] font-semibold text-ink">Your profile</h2>
            <p className="mt-1 text-[12px] text-ink-secondary">
              This is the last step. You can change these details later from Profile, and supply
              subjects are configured separately when you open the Supply section.
            </p>
            <div className="mt-4 grid gap-4 sm:grid-cols-2">
              <div className="rounded-card border border-line bg-surface p-4">
                <p className="text-[11px] uppercase tracking-wide text-ink-muted">Name</p>
                <p className="mt-1 text-[13px] font-medium text-ink">{user?.name || "—"}</p>
              </div>
              <div className="rounded-card border border-line bg-surface p-4">
                <p className="text-[11px] uppercase tracking-wide text-ink-muted">Email</p>
                <p className="mt-1 truncate text-[13px] font-medium text-ink">{user?.email || "—"}</p>
              </div>
              <div className="rounded-card border border-line bg-surface p-4">
                <p className="text-[11px] uppercase tracking-wide text-ink-muted">Scheme / branch</p>
                <p className="mt-1 text-[13px] font-medium text-ink">
                  {scheme?.code} · {branch?.name}
                </p>
              </div>
              <div className="rounded-card border border-line bg-surface p-4">
                <label htmlFor="onboarding-semester" className="text-[11px] uppercase tracking-wide text-ink-muted">
                  Semester
                </label>
                <select id="onboarding-semester" value={semester ?? ""}
                  onChange={(event) => setSemester(event.target.value ? Number(event.target.value) : null)}
                  className="mt-1 h-9 w-full rounded-md border border-line bg-paper px-2 text-[13px] text-ink focus:border-brand focus:outline-none">
                  <option value="">Not selected</option>
                  {SEMESTERS.map((number) => (
                    <option key={number} value={number}>S{number}</option>
                  ))}
                </select>
                <p className="mt-1 text-[11px] text-ink-muted">
                  Passed-out students can leave this unselected.
                </p>
              </div>
            </div>
          </>
        )}

        {error && <p className="mt-3 text-[12px] text-bad-text">{error}</p>}

        <div className="mt-5 flex items-center justify-between border-t border-line-subtle pt-4">
          <Button variant="ghost" disabled={stepIndex === 0}
            onClick={() => setStep(STEPS[Math.max(0, stepIndex - 1)].key)}>
            <ArrowLeft className="h-4 w-4" /> Back
          </Button>
          {step !== "profile" ? (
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
  );
}
