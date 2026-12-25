"use client";

import { useCallback, useEffect, useMemo, useState } from "react";
import { Filter, Search, SlidersHorizontal } from "lucide-react";
import { api } from "@/lib/api";
import type { PaperSummary, QuestionItem, QuestionPage } from "@/lib/types";
import { Button, Card, EmptyState, LoadingBlock, cn } from "@/components/ui";
import { QuestionCard } from "@/components/question-card";

const PAGE_SIZE = 15;

export function QuestionsTab({ subjectId, papers }: { subjectId: number; papers: PaperSummary[] }) {
  const [items, setItems] = useState<QuestionItem[]>([]);
  const [total, setTotal] = useState(0);
  const [offset, setOffset] = useState(0);
  const [loading, setLoading] = useState(true);
  const [showFilters, setShowFilters] = useState(false);
  const [paperId, setPaperId] = useState<string>("");
  const [module, setModule] = useState<string>("");
  const [marks, setMarks] = useState<string>("");
  const [status, setStatus] = useState<string>("");
  const [bookmarked, setBookmarked] = useState(false);
  const [search, setSearch] = useState("");
  const [debouncedSearch, setDebouncedSearch] = useState("");
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const timer = setTimeout(() => setDebouncedSearch(search), 350);
    return () => clearTimeout(timer);
  }, [search]);

  const query = useMemo(() => {
    const qs = new URLSearchParams({ limit: String(PAGE_SIZE), offset: String(offset) });
    if (paperId) qs.set("paper_id", paperId);
    if (module) qs.set("module", module);
    if (marks) qs.set("marks", marks);
    if (status) qs.set("status", status);
    if (bookmarked) qs.set("bookmarked", "true");
    if (debouncedSearch.trim()) qs.set("search", debouncedSearch.trim());
    return qs.toString();
  }, [paperId, module, marks, status, bookmarked, debouncedSearch, offset]);

  const load = useCallback(() => {
    setLoading(true);
    setError(null);
    api<QuestionPage>(`/api/subjects/${subjectId}/questions?${query}`)
      .then((page) => {
        setItems((cur) => (offset === 0 ? page.items : [...cur, ...page.items]));
        setTotal(page.total);
      })
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
  }, [subjectId, query, offset]);

  useEffect(() => { load(); }, [load]);

  const reset = () => {
    setPaperId(""); setModule(""); setMarks(""); setStatus(""); setBookmarked(false);
    setSearch(""); setDebouncedSearch(""); setOffset(0); setItems([]);
  };

  const sessionLabel = (p: PaperSummary) =>
    `${p.exam_month} ${p.exam_year} · ${p.exam_type}`;
  const activeFilters = [
    paperId, module, marks, status, bookmarked, debouncedSearch.trim(),
  ].filter(Boolean).length;

  return (
    <div className="grid min-w-0 gap-6 lg:grid-cols-[1fr_280px]">
      <div className="min-w-0">
        <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
          <p className="text-sm text-ink-secondary">
            {loading && items.length === 0 ? "Searching…" : `${total} question${total === 1 ? "" : "s"} match your filters`}
          </p>
          <Button variant="outline" size="sm" onClick={() => setShowFilters((v) => !v)}>
            <SlidersHorizontal className="h-3.5 w-3.5" /> Filters
            {activeFilters > 0 ? ` (${activeFilters})` : ""}
          </Button>
        </div>

        {showFilters && (
          <Card className="mb-4 p-3">
            <div className="flex flex-wrap items-center gap-2">
              <div className="relative min-w-0 flex-1">
                <Search className="pointer-events-none absolute left-2.5 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-ink-muted" />
                <input
                  value={search}
                  onChange={(e) => { setSearch(e.target.value); setOffset(0); setItems([]); }}
                  placeholder="Search question text…"
                  className="h-8 w-full rounded-lg border border-slate-200 bg-paper pl-8 pr-2 text-xs outline-none focus:ring-2 focus:ring-brand dark:border-slate-700 dark:bg-slate-900"
                />
              </div>
              <select value={paperId} onChange={(e) => { setPaperId(e.target.value); setOffset(0); setItems([]); }}
                className="h-8 rounded-lg border border-slate-200 bg-paper px-2 text-xs dark:border-slate-700 dark:bg-slate-900">
                <option value="">All supplementary papers</option>
                {papers.map((p) => <option key={p.id} value={p.id}>{sessionLabel(p)}</option>)}
              </select>
              <select value={module} onChange={(e) => { setModule(e.target.value); setOffset(0); setItems([]); }}
                className="h-8 rounded-lg border border-slate-200 bg-paper px-2 text-xs dark:border-slate-700 dark:bg-slate-900">
                <option value="">All modules</option>
                {[1, 2, 3, 4, 5].map((m) => <option key={m} value={m}>Module {m}</option>)}
              </select>
              <select value={marks} onChange={(e) => { setMarks(e.target.value); setOffset(0); setItems([]); }}
                className="h-8 rounded-lg border border-slate-200 bg-paper px-2 text-xs dark:border-slate-700 dark:bg-slate-900">
                <option value="">Any marks</option>
                {[2, 3, 4, 5, 6, 7, 8, 9, 10, 14].map((m) => <option key={m} value={m}>{m} marks</option>)}
              </select>
              <select value={status} onChange={(e) => { setStatus(e.target.value); setOffset(0); setItems([]); }}
                className="h-8 rounded-lg border border-slate-200 bg-paper px-2 text-xs dark:border-slate-700 dark:bg-slate-900">
                <option value="">Any status</option>
                <option value="not_started">Not started</option>
                <option value="studying">Studying</option>
                <option value="completed">Completed</option>
                <option value="needs_revision">Needs revision</option>
                <option value="confident">Confident</option>
              </select>
              <button onClick={() => { setBookmarked((v) => !v); setOffset(0); setItems([]); }}
                className={cn("flex h-8 items-center gap-1 rounded-lg border px-2 text-xs",
                  bookmarked
                    ? "border-brand bg-brand-info text-brand-hover dark:bg-brand-info dark:text-link"
                    : "border-slate-200 dark:border-slate-700")}>
                <Filter className="h-3 w-3" /> Bookmarked
              </button>
              <button onClick={reset} className="h-8 rounded-lg px-2 text-xs text-ink-secondary hover:bg-slate-100 dark:hover:bg-slate-800">
                Reset
              </button>
            </div>
          </Card>
        )}

        {error && <Card className="mb-4 p-4 text-sm text-rose-600">{error}</Card>}

        {!loading && items.length === 0 ? (
          <EmptyState title="No questions match" description="Try clearing a filter or another examination session." />
        ) : (
          <div className="min-w-0 space-y-3">
            {items.map((q) => (
              <QuestionCard key={q.id} question={q}
                onChanged={(next) => setItems((cur) => cur.map((c) => (c.id === next.id ? next : c)))} />
            ))}
          </div>
        )}

        {items.length < total && (
          <div className="mt-5 flex justify-center">
            <Button variant="outline" loading={loading} onClick={() => setOffset((o) => o + PAGE_SIZE)}>
              Load more ({total - items.length} remaining)
            </Button>
          </div>
        )}
      </div>

      <aside className="hidden lg:block">
        <Card className="sticky top-36 p-4">
          <h3 className="text-xs font-semibold uppercase tracking-wide text-ink-muted">Supplementary papers</h3>
          <div className="mt-3 space-y-1">
            {papers.map((p) => (
              <button key={p.id}
                onClick={() => { setPaperId(paperId === String(p.id) ? "" : String(p.id)); setOffset(0); setItems([]); }}
                className={cn(
                  "flex w-full items-center justify-between rounded-lg px-2.5 py-2 text-left text-xs transition-colors",
                  paperId === String(p.id)
                    ? "bg-brand-info font-medium text-brand-hover dark:bg-brand-info dark:text-link"
                    : "text-ink-secondary hover:bg-slate-50 dark:text-slate-300 dark:hover:bg-slate-800"
                )}>
                <span>{p.exam_month} {p.exam_year}</span>
                <span className="text-[11px] text-ink-muted">{p.question_count} Q</span>
              </button>
            ))}
            {papers.length === 0 && <p className="text-xs text-ink-muted">No papers ingested yet.</p>}
          </div>
          <div className="mt-4 border-t border-slate-100 pt-3 text-[12px] leading-5 text-ink-muted dark:border-slate-800">
            Questions flagged <span className="text-rose-500">Needs review</span> were extracted from
            noisy OCR and should be verified against the original paper.
          </div>
        </Card>
      </aside>
    </div>
  );
}
