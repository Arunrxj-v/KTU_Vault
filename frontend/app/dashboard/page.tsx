"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import {
  ArrowRight, BookMarked, BookOpen, GraduationCap, RotateCcw,
} from "lucide-react";
import { api } from "@/lib/api";
import { formatPercentage, formatUniqueProgress, normalizeProgress } from "@/lib/metrics";
import { useAuth } from "@/components/providers";
import type { Dashboard } from "@/lib/types";
import {
  Badge, Button, Card, EmptyState, LoadingBlock, ProgressBar, SectionTitle, Stat,
} from "@/components/ui";

const SCOPE_KEY = "supplyprep-dashboard-scope";

export default function DashboardPage() {
  const router = useRouter();
  const { user, loading, refresh } = useAuth();
  const [data, setData] = useState<Dashboard | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [scope, setScope] = useState<"backlog" | "regular">("regular");
  const [scopeLoaded, setScopeLoaded] = useState(false);

  useEffect(() => {
    const fromUrl = new URLSearchParams(window.location.search).get("scope");
    const saved = localStorage.getItem(SCOPE_KEY);
    const value = fromUrl === "regular" || fromUrl === "backlog" ? fromUrl : saved;
    if (value === "regular" || value === "backlog") setScope(value);
    setScopeLoaded(true);
    const handler = (event: Event) => {
      const detail = (event as CustomEvent<"regular" | "backlog">).detail;
      if (detail === "regular" || detail === "backlog") setScope(detail);
    };
    window.addEventListener("supplyprep-scope", handler);
    return () => window.removeEventListener("supplyprep-scope", handler);
  }, []);

  useEffect(() => {
    if (!scopeLoaded) return;
    localStorage.setItem(SCOPE_KEY, scope);
    const url = new URL(window.location.href);
    if (url.searchParams.get("scope") !== scope) {
      url.searchParams.set("scope", scope);
      window.history.replaceState(null, "", url);
    }
  }, [scope, scopeLoaded]);

  useEffect(() => {
    if (!loading && !user) router.replace("/login");
  }, [loading, user, router]);

  useEffect(() => {
    if (!user || !scopeLoaded) return;
    if (!user.onboarding_completed) {
      router.replace("/onboarding");
      return;
    }
    setData(null);
    setError(null);
    api<Dashboard>(`/api/me/dashboard?scope=${scope}`)
      .then(setData)
      .catch((e) => setError(e.message));
  }, [user, router, scope, scopeLoaded]);

  if (loading || (!data && !error)) return <div className="mx-auto max-w-7xl px-4 py-12"><LoadingBlock /></div>;

  if (error) {
    return (
      <div className="mx-auto max-w-3xl px-4 py-12">
        <Card className="p-6 text-sm text-rose-600">{error}</Card>
      </div>
    );
  }
  if (!data) return null;

  const firstName = data.user.name.split(" ")[0];
  const overall = normalizeProgress(data.overall);

  return (
    <div className="mx-auto min-w-0 max-w-7xl px-3 py-8 sm:px-6">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1 className="text-2xl font-bold tracking-tight sm:text-3xl">
            Welcome back, {firstName} <span className="align-middle text-2xl">👋</span>
          </h1>
          <p className="mt-1 flex flex-wrap items-center gap-2 text-sm text-ink-secondary">
            {data.scheme && <Badge tone="indigo">{data.scheme.name}</Badge>}
            {data.semester && <Badge>S{data.semester}</Badge>}
            <span>
              {scope === "backlog"
                ? `${data.subjects.length} backlog subject${data.subjects.length === 1 ? "" : "s"} selected`
                : `${data.subjects.length} subject${data.subjects.length === 1 ? "" : "s"} in S${data.semester ?? "—"}`}
            </span>
          </p>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          <Link href={scope === "backlog" ? "/supply" : "/subjects"}>
            <Button variant="outline" size="sm">
              {scope === "backlog" ? "Manage supply subjects" : "Browse subjects"}
            </Button>
          </Link>
        </div>
      </div>

      <div className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <Card className="flex min-w-0 items-center gap-4 p-5">
          <div className="min-w-0">
            <p className="text-sm font-semibold">Preparation progress</p>
            <p className="mt-1 break-words text-xs text-ink-secondary"
              title="Repeated questions are counted once using semantic clusters.">
              {formatUniqueProgress(overall)}
            </p>
            <ProgressBar value={overall.percentage} className="mt-2" />
            <p className="mt-1 break-words text-[12px] text-ink-muted"
              title="A concept repeated across papers counts once.">
              {formatPercentage(overall.percentage)} · Unique concepts · repeats count once
            </p>
          </div>
        </Card>
        <Stat label="Bookmarks" value={data.bookmark_count} hint="Saved for later"
          icon={<BookMarked className="h-4 w-4" />} />
        <Stat label="Revision queue" value={data.revision_count} hint="Spaced repetition"
          icon={<RotateCcw className="h-4 w-4" />} />
        <Stat label="Subjects" value={data.subjects.length}
          hint={scope === "backlog" ? "Backlogs in progress" : "Selected semester"}
          icon={<GraduationCap className="h-4 w-4" />} />
      </div>

      <div className="mt-8">
        <div>
          <SectionTitle title={scope === "backlog" ? "My Backlog Subjects" : "Semester Subjects"}
            subtitle={scope === "backlog"
              ? "Each card opens its preparation workspace"
              : "All subjects in your selected semester"}
            action={<Link href="/subjects" className="text-xs font-medium text-brand hover:underline">View all</Link>} />
          {data.subjects.length === 0 ? (
            <EmptyState icon={<BookOpen className="h-8 w-8" />}
              title={scope === "backlog" ? "No subjects selected" : "No subjects found"}
              description={scope === "backlog"
                ? "Pick your backlog subjects to start preparing."
                : "No subjects are mapped to this semester yet. Try another semester in your backlog settings."}
              action={<Link href={scope === "backlog" ? "/supply" : "/profile"}>
                <Button size="sm">{scope === "backlog" ? "Configure supply subjects" : "Change semester"}</Button>
              </Link>} />
          ) : (
            <div className="grid gap-4 sm:grid-cols-2">
              {data.subjects.map((s) => {
                const prog = normalizeProgress(s.progress);
                return (
                <Card key={s.id} className="group min-w-0 p-5 transition-shadow hover:shadow-lg">
                  <div className="flex items-start justify-between gap-2">
                    <div>
                      <div className="flex flex-wrap items-center gap-1">
                        <p className="text-xs font-medium uppercase tracking-wide text-brand dark:text-link">{s.code}</p>
                        {scope === "regular" && s.semester != null && <Badge>S{s.semester}</Badge>}
                        {scope === "regular" && s.in_backlog && <Badge tone="indigo">backlog</Badge>}
                      </div>
                      <h3 className="mt-1 font-semibold leading-snug">{s.name}</h3>
                    </div>
                  </div>
                  <p className="mt-2 break-words text-xs text-ink-secondary">
                    {prog.total_unique > 0
                      ? `${prog.completed_unique}/${prog.total_unique} unique concepts done · ${formatPercentage(prog.percentage)}`
                      : (s.note_count || s.class_count)
                        ? `${s.note_count ?? 0} module notes · ${s.class_count ?? 0} class videos`
                        : "No study material yet"}
                  </p>
                  <ProgressBar value={prog.percentage} className="mt-3" />
                  <div className="mt-4 flex items-center justify-between">
                    <Link href={`/subjects/${s.id}`}>
                      <Button size="sm" variant="secondary">Open workspace <ArrowRight className="h-3.5 w-3.5" /></Button>
                    </Link>
                  </div>
                </Card>
                );
              })}
            </div>
          )}
        </div>

      </div>
    </div>
  );
}
