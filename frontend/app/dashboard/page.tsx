"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import {
  ArrowRight, BookMarked, BookOpen, CalendarDays, Clock3, Flame, GraduationCap,
  RotateCcw, Sparkles, Target,
} from "lucide-react";
import { api, formatDate } from "@/lib/api";
import { useAuth } from "@/components/providers";
import type { Dashboard } from "@/lib/types";
import {
  Badge, Button, Card, EmptyState, LoadingBlock, ProgressBar, ProgressRing, SectionTitle, Stat,
} from "@/components/ui";

export default function DashboardPage() {
  const router = useRouter();
  const { user, loading, refresh } = useAuth();
  const [data, setData] = useState<Dashboard | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!loading && !user) router.replace("/login");
  }, [loading, user, router]);

  useEffect(() => {
    if (!user) return;
    if (!user.onboarding_completed) {
      router.replace("/onboarding");
      return;
    }
    api<Dashboard>("/api/me/dashboard").then(setData).catch((e) => setError(e.message));
  }, [user, router]);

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

  return (
    <div className="mx-auto max-w-7xl px-4 py-8 sm:px-6">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1 className="text-2xl font-bold tracking-tight sm:text-3xl">
            Welcome back, {firstName} <span className="align-middle text-2xl">👋</span>
          </h1>
          <p className="mt-1 flex flex-wrap items-center gap-2 text-sm text-slate-500">
            {data.scheme && <Badge tone="indigo">{data.scheme.name}</Badge>}
            {data.semester && <Badge>S{data.semester}</Badge>}
            <span>{data.subjects.length} backlog subject{data.subjects.length === 1 ? "" : "s"} selected</span>
          </p>
        </div>
        <Link href="/subjects">
          <Button variant="outline" size="sm">Manage subjects</Button>
        </Link>
      </div>

      <div className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <Card className="flex items-center gap-4 p-5">
          <ProgressRing value={data.overall.percentage} size={76} label="overall" />
          <div>
            <p className="text-sm font-semibold">Preparation progress</p>
            <p className="mt-1 text-xs text-slate-500">
              {data.overall.completed_unique} of {data.overall.total_unique} unique concepts
            </p>
            <p className="mt-1 text-[11px] text-slate-400">Repeats count once</p>
          </div>
        </Card>
        <Stat label="Bookmarks" value={data.bookmark_count} hint="Saved for later"
          icon={<BookMarked className="h-4 w-4" />} />
        <Stat label="Revision queue" value={data.revision_count} hint="Spaced repetition"
          icon={<RotateCcw className="h-4 w-4" />} />
        <Stat label="Subjects" value={data.subjects.length} hint="Backlogs in progress"
          icon={<GraduationCap className="h-4 w-4" />} />
      </div>

      <div className="mt-8 grid gap-6 lg:grid-cols-3">
        <div className="lg:col-span-2">
          <SectionTitle title="My Backlog Subjects"
            subtitle="Each card opens its preparation workspace"
            action={<Link href="/subjects" className="text-xs font-medium text-indigo-600 hover:underline">View all</Link>} />
          {data.subjects.length === 0 ? (
            <EmptyState icon={<BookOpen className="h-8 w-8" />} title="No subjects selected"
              description="Pick your backlog subjects to start preparing."
              action={<Link href="/onboarding"><Button size="sm">Select subjects</Button></Link>} />
          ) : (
            <div className="grid gap-4 sm:grid-cols-2">
              {data.subjects.map((s) => (
                <Card key={s.id} className="group p-5 transition-shadow hover:shadow-lg">
                  <div className="flex items-start justify-between gap-2">
                    <div>
                      <p className="text-xs font-medium uppercase tracking-wide text-indigo-600 dark:text-indigo-400">{s.code}</p>
                      <h3 className="mt-1 font-semibold leading-snug">{s.name}</h3>
                    </div>
                    <ProgressRing value={s.progress.percentage} size={56} stroke={5} />
                  </div>
                  <p className="mt-2 text-xs text-slate-500">
                    {s.progress.completed_unique}/{s.progress.total_unique} unique concepts done
                  </p>
                  <ProgressBar value={s.progress.percentage} className="mt-3" />
                  <div className="mt-4 flex items-center justify-between">
                    <Link href={`/subjects/${s.id}`}>
                      <Button size="sm" variant="secondary">Open workspace <ArrowRight className="h-3.5 w-3.5" /></Button>
                    </Link>
                    {s.has_predicted && <Badge tone="green"><Sparkles className="h-3 w-3" /> predicted</Badge>}
                  </div>
                </Card>
              ))}
            </div>
          )}
        </div>

        <div className="space-y-6">
          <div>
            <SectionTitle title="Continue studying" />
            <Card className="p-5">
              {data.recently_studied.length === 0 ? (
                <p className="text-sm text-slate-500">Nothing studied yet. Open a subject to begin.</p>
              ) : (
                <ul className="space-y-3">
                  {data.recently_studied.map((r) => (
                    <li key={r.question_id} className="border-b border-slate-100 pb-3 last:border-0 last:pb-0 dark:border-slate-800">
                      <p className="line-clamp-2 text-sm">{r.question_text}</p>
                      <div className="mt-1 flex items-center gap-2 text-[11px] text-slate-400">
                        <Badge tone={r.status === "completed" ? "green" : "indigo"}>{r.status.replace("_", " ")}</Badge>
                        <span>{formatDate(r.updated_at)}</span>
                      </div>
                    </li>
                  ))}
                </ul>
              )}
            </Card>
          </div>

          <div>
            <SectionTitle title="Upcoming examinations" />
            <Card className="p-5">
              {data.upcoming_exams.length === 0 ? (
                <div className="flex items-start gap-2 text-sm text-slate-500">
                  <CalendarDays className="mt-0.5 h-4 w-4 shrink-0 text-slate-400" />
                  <span>{data.upcoming_exams_note} We never display invented examination dates.</span>
                </div>
              ) : (
                <ul className="space-y-2 text-sm">
                  {data.upcoming_exams.map((e, i) => (
                    <li key={i} className="flex items-center justify-between">
                      <span>{e.subject}</span><span className="text-slate-500">{e.date}</span>
                    </li>
                  ))}
                </ul>
              )}
            </Card>
          </div>

          <Card className="bg-indigo-50/70 p-5 dark:bg-indigo-950/30">
            <div className="flex items-center gap-2 text-sm font-semibold text-indigo-800 dark:text-indigo-200">
              <Target className="h-4 w-4" /> Daily focus
            </div>
            <p className="mt-2 text-sm leading-6 text-indigo-900/80 dark:text-indigo-100/80">
              Work through one paper, then revise its repeated concepts. Consistency beats
              marathon sessions.
            </p>
            <div className="mt-3 flex items-center gap-3 text-[11px] text-indigo-700/70 dark:text-indigo-300/70">
              <span className="flex items-center gap-1"><Flame className="h-3.5 w-3.5" /> keep the streak</span>
              <span className="flex items-center gap-1"><Clock3 className="h-3.5 w-3.5" /> 25 min blocks</span>
            </div>
          </Card>
        </div>
      </div>
    </div>
  );
}
