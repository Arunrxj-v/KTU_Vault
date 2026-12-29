"use client";

import { useState } from "react";
import { Flag } from "lucide-react";
import { api } from "@/lib/api";
import { useAuth } from "@/components/providers";

const REPORT_OPTIONS = [
  { category: "video_poor_audio", label: "Poor audio" },
  { category: "video_unclear_explanation", label: "Unclear explanation" },
  { category: "video_unreadable_writing", label: "Unreadable writing" },
  { category: "video_wrong_topic", label: "Wrong topic" },
  { category: "video_incorrect_teaching", label: "Incorrect teaching" },
  { category: "video_broken_link", label: "Broken link" },
] as const;

export function VideoReportButton({
  questionId,
  videoUrl,
}: {
  questionId: number;
  videoUrl: string;
}) {
  const { user } = useAuth();
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState<string | null>(null);

  const submitReport = async (category: string, label: string) => {
    if (busy) return;
    if (!user) {
      setMessage("Sign in to report a video.");
      return;
    }
    setBusy(true);
    setMessage(null);
    try {
      await api("/api/error-reports", {
        method: "POST",
        json: {
          question_id: questionId,
          category,
          description: `Reported from video player: ${label}`,
          video_url: videoUrl,
        },
      });
      setMessage("Thanks — our team will review this video.");
    } catch (err) {
      setMessage(err instanceof Error ? err.message : "Could not submit video report.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <details className="mt-2 text-[12px] text-ink-muted">
      <summary className="inline-flex cursor-pointer list-none items-center gap-1 rounded-md border border-line bg-paper px-2 py-1 font-medium text-ink-muted transition-colors hover:bg-surface">
        <Flag className="h-3 w-3" />
        Report video
      </summary>
      <div className="mt-1.5 flex max-w-md flex-wrap gap-1.5 rounded-md border border-line bg-paper p-2">
        {REPORT_OPTIONS.map((option) => (
          <button
            key={option.category}
            type="button"
            disabled={busy}
            onClick={() => void submitReport(option.category, option.label)}
            className="rounded-md border border-line bg-paper px-2 py-1 text-[12px] font-medium text-ink-muted transition-colors hover:bg-surface disabled:cursor-not-allowed disabled:opacity-60"
          >
            {option.label}
          </button>
        ))}
      </div>
      {message && (
        <p className="mt-1.5 text-[12px] text-ink-secondary">{message}</p>
      )}
    </details>
  );
}
