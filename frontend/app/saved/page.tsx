"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { Bookmark, Filter } from "lucide-react";
import { api, formatDate } from "@/lib/api";
import { useAuth } from "@/components/providers";
import { Badge, EmptyState, LoadingBlock } from "@/components/ui";

interface SavedItem {
  question_id: number;
  question_text: string;
  marks?: number | null;
  module?: number | null;
  bookmarked_at: string;
  subject_id: number;
  subject_code?: string;
  subject_name?: string;
  paper_id: number;
  exam_year?: number | null;
  exam_month?: string | null;
  exam_type?: string | null;
  section?: string | null;
  question_number?: string | null;
  subquestion?: string | null;
}

export default function SavedPage() {
  const router = useRouter();
  const { user, loading } = useAuth();
  const [items, setItems] = useState<SavedItem[] | null>(null);
  const [subject, setSubject] = useState("");
  const [session, setSession] = useState("");

  useEffect(() => {
    if (!loading && !user) router.replace("/login");
  }, [loading, user, router]);

  useEffect(() => {
    if (!user) return;
    api<SavedItem[]>("/api/me/bookmarks").then(setItems).catch(() => setItems([]));
  }, [user]);

  const subjects = useMemo(
    () => Array.from(new Map((items || []).map((i) => [i.subject_id, i])).values()),
    [items]
  );
  const sessions = useMemo(
    () => Array.from(new Set((items || []).map((i) => `${i.exam_month} ${i.exam_year}`))),
    [items]
  );
  const filtered = (items || []).filter((i) => {
    if (subject && String(i.subject_id) !== subject) return false;
    if (session && `${i.exam_month} ${i.exam_year}` !== session) return false;
    return true;
  });

  if (loading || items === null) {
    return <div className="mx-auto min-w-0 max-w-6xl px-3 py-8"><LoadingBlock /></div>;
  }

  return (
    <div className="mx-auto min-w-0 max-w-6xl px-3 py-6 sm:px-6">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1 className="text-2xl font-bold tracking-heading text-ink">Saved questions</h1>
          <p className="mt-1 text-[13px] text-ink-secondary">
            Bookmarked questions from every subject and session.
          </p>
        </div>
        <div className="flex flex-wrap items-center gap-2 text-[12px]">
          <Filter className="h-3.5 w-3.5 text-ink-muted" />
          <select value={subject} onChange={(e) => setSubject(e.target.value)}
            aria-label="Filter by subject"
            className="h-8 rounded-md border border-line bg-paper px-2 text-[12px]">
            <option value="">All subjects</option>
            {subjects.map((s) => (
              <option key={s.subject_id} value={s.subject_id}>{s.subject_code} · {s.subject_name}</option>
            ))}
          </select>
          <select value={session} onChange={(e) => setSession(e.target.value)}
            aria-label="Filter by session"
            className="h-8 rounded-md border border-line bg-paper px-2 text-[12px]">
            <option value="">All sessions</option>
            {sessions.map((s) => <option key={s} value={s}>{s}</option>)}
          </select>
        </div>
      </div>

      {filtered.length === 0 ? (
        <div className="mt-6">
          <EmptyState icon={<Bookmark className="h-8 w-8" />} title="Nothing saved yet"
            description="Use the bookmark button on any question to keep it here." />
        </div>
      ) : (
        <div className="mt-5 space-y-3">
          {filtered.map((item) => (
            <article key={item.question_id}
              className="rounded-card border border-line bg-paper p-4 sm:p-5">
              <div className="flex flex-wrap items-center gap-1.5">
                <span className="rounded bg-brand-info px-1.5 py-0.5 text-[12px] font-semibold text-brand">
                  Q{item.question_number}{item.subquestion || ""}
                </span>
                {item.marks != null && <Badge tone="indigo">{item.marks} marks</Badge>}
                {item.module != null && <Badge>Module {item.module}</Badge>}
                <Badge>{item.exam_month} {item.exam_year}</Badge>
                <span className="text-[12px] text-ink-muted">saved {formatDate(item.bookmarked_at)}</span>
              </div>
              <p className="mt-2 line-clamp-3 whitespace-pre-wrap text-[14px] leading-6 text-ink-body">
                {item.question_text}
              </p>
              <div className="mt-3 flex items-center gap-3">
                <Link href={`/subjects/${item.subject_id}/questions/${item.question_id}`}
                  className="text-[12px] font-medium text-link hover:underline">
                  Open answer →
                </Link>
                <Link href={`/subjects/${item.subject_id}/papers/${item.paper_id}`}
                  className="text-[12px] text-ink-muted hover:text-ink hover:underline">
                  View paper
                </Link>
              </div>
            </article>
          ))}
        </div>
      )}
    </div>
  );
}
