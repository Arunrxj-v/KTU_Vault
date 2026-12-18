"use client";

import { useState } from "react";
import { AlertTriangle, History, Sparkles, Target } from "lucide-react";
import { api } from "@/lib/api";
import type { AnswerPayload, ImportantItem, ImportantPayload } from "@/lib/types";
import { Badge, Button, Card, EmptyState, LoadingBlock, SectionTitle } from "@/components/ui";
import { Markdown } from "@/components/markdown";

const GROUPS = [
  { key: "high", title: "High priority", tone: "green" as const, icon: Target,
    description: "Strongest historical evidence and marks weightage." },
  { key: "medium", title: "Medium priority", tone: "amber" as const, icon: History,
    description: "Repeated concepts with moderate evidence." },
  { key: "lower", title: "Lower historical priority", tone: "neutral" as const, icon: Sparkles,
    description: "Seen less often. Still part of the syllabus — do not skip blindly." },
];

function ImportantCard({ item }: { item: ImportantItem }) {
  const [open, setOpen] = useState(false);
  const [answer, setAnswer] = useState<AnswerPayload | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const toggle = async () => {
    if (open) { setOpen(false); return; }
    setOpen(true);
    if (answer) return;
    setLoading(true);
    try {
      setAnswer(await api<AnswerPayload>(`/api/questions/${item.question_id}/answer`));
    } catch (e) {
      setError(e instanceof Error ? e.message : "Answer unavailable");
    } finally {
      setLoading(false);
    }
  };

  return (
    <Card className="p-4">
      <div className="flex flex-wrap items-center gap-1.5">
        {item.marks != null && <Badge tone="indigo">{item.marks} marks</Badge>}
        {item.module != null && <Badge>Module {item.module}</Badge>}
        <Badge tone="green">appeared ×{item.appearances}</Badge>
        <Badge tone="amber">score {Math.round(item.importance_score)}</Badge>
        {item.answer_available && <Badge>answer</Badge>}
      </div>
      <p className="mt-2 text-sm leading-6">{item.question_text}</p>
      {item.evidence?.statement && (
        <p className="mt-2 flex items-start gap-1.5 text-[11px] leading-5 text-slate-500">
          <History className="mt-0.5 h-3 w-3 shrink-0" /> {item.evidence.statement}
        </p>
      )}
      <div className="mt-3 flex items-center gap-2">
        <Button size="sm" variant="secondary" onClick={() => void toggle()} loading={loading}>
          {open ? "Hide Answer" : "View Answer"}
        </Button>
        {item.topic && <span className="text-[11px] text-slate-400">{item.topic}</span>}
      </div>
      {open && (
        <div className="mt-3 rounded-lg bg-slate-50 p-3 dark:bg-slate-950">
          {error ? (
            <p className="flex items-start gap-2 text-xs text-amber-700 dark:text-amber-300">
              <AlertTriangle className="mt-0.5 h-3.5 w-3.5" />
              No verified answer yet for this question. It is queued for review rather than filled with invented content.
            </p>
          ) : loading ? <LoadingBlock label="Loading answer…" /> : answer ? (
            <>
              <Markdown>{answer.content_md}</Markdown>
              <p className="mt-2 text-[10px] text-slate-400">{answer.notice}</p>
            </>
          ) : null}
        </div>
      )}
    </Card>
  );
}

export function ImportantTab({ subjectId, data }: { subjectId: number; data: ImportantPayload | null }) {
  if (!data) return <LoadingBlock label="Ranking important questions…" />;
  return (
    <div className="space-y-8">
      <p className="rounded-lg border border-slate-200 bg-white p-3 text-xs text-slate-500 dark:border-slate-800 dark:bg-slate-900">
        {data.note}
      </p>
      {GROUPS.map((group) => {
        const items = data[group.key as "high" | "medium" | "lower"];
        return (
          <section key={group.key}>
            <SectionTitle
              title={`${group.title} (${items.length})`}
              subtitle={group.description}
            />
            {items.length === 0 ? (
              <EmptyState title="Nothing in this bucket yet" />
            ) : (
              <div className="grid gap-3 md:grid-cols-2">
                {items.map((item) => <ImportantCard key={`${group.key}-${item.cluster_id}`} item={item} />)}
              </div>
            )}
          </section>
        );
      })}
    </div>
  );
}
