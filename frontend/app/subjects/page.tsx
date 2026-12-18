"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { ArrowRight, Check, Save } from "lucide-react";
import { api } from "@/lib/api";
import { useAuth } from "@/components/providers";
import type { SubjectSummary } from "@/lib/types";
import { Badge, Button, EmptyState, LoadingBlock, ProgressBar, cn } from "@/components/ui";

export default function SubjectsPage() {
  const router = useRouter();
  const { user, loading } = useAuth();
  const [all, setAll] = useState<SubjectSummary[] | null>(null);
  const [selected, setSelected] = useState<number[]>([]);
  const [saved, setSaved] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!loading && !user) router.replace("/login");
  }, [loading, user, router]);

  useEffect(() => {
    if (!user) return;
    const schemeId = user.preferred_scheme_id;
    if (!schemeId) { router.replace("/onboarding"); return; }
    const qs = new URLSearchParams({ scheme_id: String(schemeId) });
    if (user.preferred_branch_id) qs.set("branch_id", String(user.preferred_branch_id));
    Promise.all([api<SubjectSummary[]>(`/api/catalog/subjects?${qs}`), api<{ id: number }[]>("/api/me/subjects")])
      .then(([subjects, mine]) => {
        setAll(subjects);
        setSelected(mine.map((m) => m.id));
      })
      .catch((e) => setError(e.message));
  }, [user, router]);

  const save = async () => {
    setBusy(true);
    setError(null);
    try {
      await api("/api/me/subjects", { method: "PUT", json: { subject_ids: selected } });
      setSaved(true);
      setTimeout(() => setSaved(false), 2500);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Failed to save");
    } finally {
      setBusy(false);
    }
  };

  if (loading || !all) return <div className="mx-auto max-w-6xl px-4 py-12"><LoadingBlock /></div>;

  return (
    <div className="mx-auto max-w-6xl px-4 py-8 sm:px-6">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1 className="text-2xl font-bold tracking-tight sm:text-3xl">Subjects</h1>
          <p className="mt-1 text-sm text-slate-500">
            Select the backlog subjects you are preparing for. Saved to your account.
          </p>
        </div>
        <Button onClick={() => void save()} loading={busy}>
          <Save className="h-4 w-4" /> {saved ? "Saved" : "Save selection"}
        </Button>
      </div>

      {error && <p className="mt-4 text-sm text-rose-600">{error}</p>}

      {all.length === 0 ? (
        <div className="mt-8">
          <EmptyState title="No subjects available for your scheme and branch yet"
            description="Verified curriculum data is still being added for this combination." />
        </div>
      ) : (
        <div className="mt-6 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
          {all.map((s) => {
            const isSelected = selected.includes(s.id);
            return (
              <div key={s.id} className={cn(
                "rounded-xl border p-4 transition-all",
                isSelected
                  ? "border-indigo-500 bg-indigo-50/50 ring-2 ring-indigo-500/15 dark:bg-indigo-950/30"
                  : "border-slate-200 bg-white dark:border-slate-800 dark:bg-slate-900"
              )}>
                <div className="flex items-start justify-between gap-2">
                  <div>
                    <p className="text-xs font-semibold uppercase text-indigo-600 dark:text-indigo-400">{s.code}</p>
                    <h3 className="mt-0.5 text-sm font-semibold leading-snug">{s.name}</h3>
                    <p className="mt-0.5 text-[11px] text-slate-500">
                      {s.semester ? `S${s.semester}` : "All semesters"}{s.credits ? ` · ${s.credits} credits` : ""}
                    </p>
                  </div>
                  <button
                    aria-label={isSelected ? "Remove subject" : "Add subject"}
                    onClick={() => setSelected((cur) => isSelected ? cur.filter((id) => id !== s.id) : [...cur, s.id])}
                    className={cn(
                      "flex h-6 w-6 shrink-0 items-center justify-center rounded-full border transition-colors",
                      isSelected
                        ? "border-indigo-600 bg-indigo-600 text-white"
                        : "border-slate-300 text-transparent hover:border-indigo-400 dark:border-slate-600"
                    )}
                  >
                    <Check className="h-3.5 w-3.5" />
                  </button>
                </div>
                <div className="mt-3 flex flex-wrap gap-1 text-[10px] text-slate-500">
                  <Badge>{s.supplementary_paper_count} papers</Badge>
                  <Badge>{s.question_count} questions</Badge>
                  {s.syllabus_available && <Badge tone="green">syllabus</Badge>}
                </div>
                {isSelected && (
                  <Link href={`/subjects/${s.id}`}
                    className="mt-3 inline-flex items-center gap-1 text-xs font-medium text-indigo-600 hover:underline dark:text-indigo-400">
                    Open workspace <ArrowRight className="h-3 w-3" />
                  </Link>
                )}
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}
