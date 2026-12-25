"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { AlertCircle, ArrowRight, FileText, RefreshCw, Search } from "lucide-react";
import { api } from "@/lib/api";
import type { RecentPaper } from "@/lib/types";

export default function PapersPage() {
  const [papers, setPapers] = useState<RecentPaper[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [query, setQuery] = useState("");

  const load = () => {
    setError(null);
    api<RecentPaper[]>("/api/papers/recent?limit=50")
      .then(setPapers)
      .catch((e) => { setPapers([]); setError(e.message || "Could not load papers"); });
  };

  useEffect(load, []);

  const rows = useMemo(() => {
    const q = query.trim().toLowerCase();
    return (papers || []).filter((p) =>
      !q || `${p.subject_code} ${p.subject_name} ${p.exam_month} ${p.exam_year} ${p.exam_type}`.toLowerCase().includes(q));
  }, [papers, query]);

  return (
    <div className="mx-auto min-w-0 max-w-6xl px-3 py-6 sm:px-6">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1 className="text-2xl font-bold tracking-heading text-ink">Supplementary papers</h1>
          <p className="mt-1 text-[13px] text-ink-secondary">
            Recently collected KTU supplementary examination papers.
          </p>
        </div>
        <div className="relative w-full sm:w-80">
          <Search className="pointer-events-none absolute left-2.5 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-ink-muted" />
          <input value={query} onChange={(e) => setQuery(e.target.value)}
            placeholder="Search by code, subject or session…"
            aria-label="Search papers"
            className="h-9 w-full rounded-md border border-line bg-paper pl-8 pr-3 text-[12px] text-ink placeholder:text-ink-muted focus:border-brand focus:outline-none" />
        </div>
      </div>

      {error && (
        <div className="mt-4 flex items-center justify-between gap-3 rounded-card border border-line bg-warn-bg px-4 py-3 text-[12px] text-warn-text">
          <span className="flex items-center gap-2"><AlertCircle className="h-4 w-4" /> {error}</span>
          <button onClick={load} className="flex items-center gap-1 font-medium hover:underline">
            <RefreshCw className="h-3.5 w-3.5" /> Retry
          </button>
        </div>
      )}

      <div className="mt-4 overflow-x-auto rounded-card border border-line bg-paper">
        <table className="w-full min-w-[760px] text-left text-[13px]">
          <thead className="bg-tablehead text-[12px] uppercase tracking-wide text-ink-muted">
            <tr>
              <th className="px-4 py-2.5 font-medium">Code</th>
              <th className="px-4 py-2.5 font-medium">Paper</th>
              <th className="px-4 py-2.5 font-medium">Format</th>
              <th className="px-4 py-2.5 text-right font-medium">Action</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-line-subtle">
            {papers === null ? (
              <tr><td colSpan={4} className="px-4 py-8 text-center text-ink-muted">Loading papers…</td></tr>
            ) : rows.length === 0 ? (
              <tr><td colSpan={4} className="px-4 py-8 text-center text-ink-muted">
                No papers match.
              </td></tr>
            ) : rows.map((p) => (
              <tr key={p.paper_id} className="transition-colors hover:bg-canvas">
                <td className="whitespace-nowrap px-4 py-3 font-medium text-brand">{p.subject_code}</td>
                <td className="px-4 py-3 text-ink">
                  {p.exam_month} {p.exam_year} {p.exam_type} — {p.subject_name}
                </td>
                <td className="whitespace-nowrap px-4 py-3 text-[12px] text-ink-muted">
                  {p.question_count} Q · {p.max_marks ? `${p.max_marks} marks` : "marks n/a"}
                  {p.duration_minutes ? ` · ${p.duration_minutes / 60}h` : ""}
                </td>
                <td className="whitespace-nowrap px-4 py-3 text-right">
                  <Link href={`/subjects/${p.subject_id}/papers/${p.paper_id}`}
                    className="inline-flex items-center gap-1 text-[12px] font-medium text-link hover:underline">
                    <FileText className="h-3.5 w-3.5" /> Scan questions <ArrowRight className="h-3 w-3" />
                  </Link>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
