"use client";

import { useCallback, useEffect, useState, type ReactNode } from "react";
import { AlertTriangle, RefreshCw, Youtube } from "lucide-react";
import { api } from "@/lib/api";
import {
  Badge,
  Button,
  Card,
  EmptyState,
  LoadingBlock,
  SectionTitle,
} from "@/components/ui";

interface VideoRef {
  video_id?: string;
  url?: string;
  title?: string;
  channel?: string;
}

interface CandidateSummary {
  video_id?: string;
  url?: string;
  title?: string;
  channel?: string;
  status?: string;
  total_score?: number | null;
  confidence?: string;
  mandatory_rejections?: unknown;
  unresolved_checks?: unknown;
  academic_relevance?: Record<string, unknown> | null;
  audio_status?: string | null;
  visual_status?: string | null;
  transcript_word_count?: number;
  discovery_source?: string;
  lexical_overlap?: number;
}

interface ProposedEvidence {
  audio_evidence?: Record<string, unknown> | null;
  visual_evidence?: Record<string, unknown> | null;
  academic_relevance?: Record<string, unknown> | null;
  teaching_quality?: Record<string, unknown> | null;
  verification_confidence?: string;
  unresolved_checks?: unknown;
  rejection_reasons?: unknown;
  transcript_word_count?: number;
}

interface ReviewItem {
  id?: string | number;
  question_id?: number;
  subject_code?: string;
  subject_name?: string;
  question_text?: string;
  question_integrity?: string;
  integrity_reason?: string | null;
  requires_admin_approval?: boolean;
  existing_video?: VideoRef | null;
  proposed_video?: VideoRef | null;
  audio_evidence?: Record<string, unknown> | null;
  visual_evidence?: Record<string, unknown> | null;
  academic_relevance?: Record<string, unknown> | null;
  teaching_quality?: Record<string, unknown> | null;
  proposed_evidence?: ProposedEvidence | null;
  existing_evidence?: ProposedEvidence | null;
  candidate_summary?: CandidateSummary[];
  discovery_errors?: string[];
  verification_confidence?: string;
  unresolved_checks?: unknown;
  rejection_reasons?: unknown;
  decision?: string;
  status?: string;
  created_at?: string;
  reviewed_at?: string | null;
  review_note?: string | null;
}

function fmt(value: unknown, digits = 1): string {
  if (typeof value === "number" && Number.isFinite(value)) {
    return value.toFixed(digits);
  }
  if (typeof value === "string" && value.trim()) return value;
  return "—";
}

function asRecord(value: unknown): Record<string, unknown> {
  return value && typeof value === "object" && !Array.isArray(value)
    ? (value as Record<string, unknown>)
    : {};
}

function asStringList(value: unknown): string[] {
  if (Array.isArray(value)) {
    return value.map((entry) =>
      typeof entry === "string" ? entry : JSON.stringify(entry)
    );
  }
  if (typeof value === "string" && value.trim()) return [value];
  return [];
}

function failedCheckNames(checks: unknown): string[] {
  if (!checks) return [];
  if (Array.isArray(checks)) return checks.map((entry) => String(entry));
  if (typeof checks !== "object") return [];
  return Object.entries(checks as Record<string, unknown>)
    .filter(([, value]) => {
      if (value === false) return true;
      if (value && typeof value === "object" && !Array.isArray(value)) {
        const record = value as Record<string, unknown>;
        if (record.passed === false || record.ok === false) return true;
        if (record.status === "failed" || record.status === "fail") return true;
      }
      return false;
    })
    .map(([key]) => key);
}

function statusTone(status?: string): "amber" | "green" | "rose" | "neutral" | "indigo" {
  if (status === "pending" || status === "manual_review") return "amber";
  if (status === "applied" || status === "approved" || status === "verified") return "green";
  if (status === "rejected" || status === "failed") return "rose";
  return "neutral";
}

function VideoBlock({
  video,
  emptyLabel,
}: {
  video?: VideoRef | null;
  emptyLabel: string;
}) {
  if (!video || typeof video !== "object" || !video.url) {
    return <p className="text-[12px] text-ink-muted">{emptyLabel}</p>;
  }
  return (
    <a
      href={video.url}
      target="_blank"
      rel="noreferrer"
      title={video.title || video.url}
      className="flex min-w-0 items-center gap-1.5 rounded-md border border-line bg-paper px-2.5 py-1.5 text-[12px] text-ink transition-colors hover:bg-surface"
    >
      <Youtube className="h-3.5 w-3.5 shrink-0 text-red-500" />
      <span className="min-w-0 flex-1">
        <span className="block truncate font-medium">
          {video.title || video.video_id || video.url}
        </span>
        <span className="block truncate text-[11px] text-ink-muted">
          {video.channel || "Unknown channel"}
        </span>
      </span>
    </a>
  );
}

function Detail({ label, children }: { label: string; children: ReactNode }) {
  return (
    <div className="min-w-0">
      <dt className="text-[11px] font-medium uppercase tracking-wide text-ink-muted">
        {label}
      </dt>
      <dd className="mt-0.5 break-words text-[12px] text-ink-secondary">
        {children}
      </dd>
    </div>
  );
}

export function VideoReviewQueue() {
  const [items, setItems] = useState<ReviewItem[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState<string | null>(null);
  const [confirmIntegrity, setConfirmIntegrity] = useState<Record<string, boolean>>({});

  const load = useCallback(async () => {
    setError(null);
    try {
      const data = await api<ReviewItem[]>("/api/admin/video-review-queue");
      setItems(Array.isArray(data) ? data : []);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load video review queue");
      setItems((current) => current ?? []);
    }
  }, []);

  useEffect(() => {
    void load();
  }, [load]);

  const act = async (item: ReviewItem, action: "approve" | "reject") => {
    if (item.id === undefined || item.id === null) return;
    const id = String(item.id);
    setBusy(`${id}:${action}`);
    setError(null);
    try {
      const needsIntegrityConfirm =
        item.question_integrity === "manual_review" || item.requires_admin_approval === true;
      const result = await api<{ status?: string }>(
        `/api/admin/video-review-queue/${encodeURIComponent(id)}`,
        {
          method: "PATCH",
          json: {
            action,
            confirm_integrity: action === "approve" && needsIntegrityConfirm
              ? confirmIntegrity[id] === true
              : false,
          },
        }
      );
      const nextStatus = result?.status || (action === "approve" ? "applied" : "rejected");
      setItems((current) =>
        (current || []).map((row) =>
          String(row.id) === id
            ? { ...row, status: nextStatus, reviewed_at: new Date().toISOString() }
            : row
        )
      );
    } catch (err) {
      setError(err instanceof Error ? err.message : "Video review action failed");
    } finally {
      setBusy(null);
    }
  };

  const pendingCount = (items || []).filter(
    (item) => item.status === "pending" || item.status === "manual_review"
  ).length;

  return (
    <section>
      <SectionTitle
        title="Video quality review queue"
        subtitle="Review proposed replacement videos before applying them"
        action={
          <Button size="sm" variant="outline" onClick={() => void load()}>
            <RefreshCw className="h-3.5 w-3.5" /> Refresh
          </Button>
        }
      />

      {error && (
        <Card className="mb-3 flex items-start gap-2 border-rose-200 p-3 text-[12px] text-rose-700">
          <AlertTriangle className="mt-0.5 h-3.5 w-3.5 shrink-0" />
          <span>{error}</span>
        </Card>
      )}

      {items === null ? (
        <LoadingBlock label="Loading video review queue…" />
      ) : items.length === 0 ? (
        <EmptyState
          title="No video quality reviews pending"
          description="Flagged videos awaiting a replacement decision will appear here."
        />
      ) : (
        <div className="space-y-4">
          <p className="text-[12px] text-ink-muted">
            {items.length} item{items.length === 1 ? "" : "s"} · {pendingCount} awaiting review
          </p>
          {items.map((item, index) => {
            const key = item.id !== undefined && item.id !== null ? String(item.id) : `item-${index}`;
            const status = item.status || "pending";
            const canReview = status === "pending" || status === "manual_review";
            const existingEvidence = asRecord(item.existing_evidence);
            const hasExistingEvidence = Object.keys(existingEvidence).length > 0;
            const audio = hasExistingEvidence
              ? asRecord(existingEvidence.audio_evidence)
              : asRecord(item.audio_evidence);
            const audioMetrics = asRecord(audio.metrics);
            const visual = hasExistingEvidence
              ? asRecord(existingEvidence.visual_evidence)
              : asRecord(item.visual_evidence);
            const visualMetrics = asRecord(visual.metrics);
            const academic = hasExistingEvidence
              ? asRecord(existingEvidence.academic_relevance)
              : asRecord(item.academic_relevance);
            const teaching = hasExistingEvidence
              ? asRecord(existingEvidence.teaching_quality)
              : asRecord(item.teaching_quality);
            const failedChecks = Array.from(
              new Set([
                ...asStringList(audio.failed_checks),
                ...failedCheckNames(audio.checks),
              ])
            );
            const unresolved = asStringList(
              hasExistingEvidence ? existingEvidence.unresolved_checks : item.unresolved_checks
            );
            const rejectionReasons = asStringList(
              hasExistingEvidence ? existingEvidence.rejection_reasons : item.rejection_reasons
            );
            const dimensions = asRecord(teaching.dimensions);
            const dimensionEntries = Object.entries(dimensions);
            const candidates = Array.isArray(item.candidate_summary) ? item.candidate_summary : [];
            const proposedEvidence = asRecord(item.proposed_evidence);
            const proposedAudio = asRecord(proposedEvidence.audio_evidence);
            const proposedVisual = asRecord(proposedEvidence.visual_evidence);
            const proposedAcademic = asRecord(proposedEvidence.academic_relevance);
            const needsIntegrityConfirm =
              item.question_integrity === "manual_review" || item.requires_admin_approval === true;
            const integrityConfirmed = confirmIntegrity[key] === true;
            const discoveryErrors = asStringList(item.discovery_errors);

            return (
              <Card key={key} className="min-w-0 p-4">
                <div className="flex flex-wrap items-start justify-between gap-2">
                  <div className="min-w-0">
                    <div className="flex flex-wrap items-center gap-1.5">
                      <Badge tone="indigo">Q{item.question_id ?? "—"}</Badge>
                      <span className="text-[12px] font-medium text-ink-secondary">
                        {[item.subject_code, item.subject_name].filter(Boolean).join(" · ") || "Unknown subject"}
                      </span>
                      {item.question_integrity && (
                        <Badge tone={item.question_integrity === "verified" ? "green" : "amber"}>
                          {item.question_integrity.replace(/_/g, " ")}
                        </Badge>
                      )}
                      {item.decision && (
                        <Badge tone={item.decision === "replace" ? "indigo" : statusTone(item.decision)}>
                          decision: {item.decision.replace(/_/g, " ")}
                        </Badge>
                      )}
                      <Badge tone={statusTone(status)}>{status.replace(/_/g, " ")}</Badge>
                    </div>
                    <p className="mt-1.5 line-clamp-2 text-[13px] text-ink">
                      {item.question_text || "Question text unavailable"}
                    </p>
                  </div>
                  {canReview && (
                    <div className="flex shrink-0 flex-col items-end gap-1.5">
                      <div className="flex items-center gap-2">
                        <Button
                          size="sm"
                          variant="success"
                          loading={busy === `${key}:approve`}
                          disabled={
                            busy !== null ||
                            !item.proposed_video ||
                            (needsIntegrityConfirm && !integrityConfirmed)
                          }
                          onClick={() => void act(item, "approve")}
                        >
                          Approve replacement
                        </Button>
                        <Button
                          size="sm"
                          variant="outline"
                          loading={busy === `${key}:reject`}
                          disabled={busy !== null}
                          onClick={() => void act(item, "reject")}
                        >
                          Reject
                        </Button>
                      </div>
                      {needsIntegrityConfirm && item.proposed_video && (
                        <label className="flex max-w-xs items-start gap-1.5 text-[11px] text-ink-secondary">
                          <input
                            type="checkbox"
                            className="mt-0.5"
                            checked={integrityConfirmed}
                            onChange={(event) =>
                              setConfirmIntegrity((current) => ({
                                ...current,
                                [key]: event.target.checked,
                              }))
                            }
                          />
                          <span>
                            I confirmed the extracted question text matches the source
                            {item.integrity_reason ? ` (${item.integrity_reason})` : ""}.
                          </span>
                        </label>
                      )}
                    </div>
                  )}
                </div>
                {item.integrity_reason && (
                  <p className="mt-1.5 text-[11px] text-amber-700">
                    Integrity note: {item.integrity_reason}
                  </p>
                )}

                <div className="mt-3 grid gap-3 md:grid-cols-2">
                  <div className="min-w-0 rounded-md border border-line-subtle bg-surface/40 p-2.5">
                    <p className="text-[11px] font-semibold uppercase tracking-wide text-ink-muted">
                      Existing video
                    </p>
                    <div className="mt-1.5">
                      <VideoBlock video={item.existing_video} emptyLabel="No existing video" />
                    </div>
                  </div>
                  <div className="min-w-0 rounded-md border border-line-subtle bg-surface/40 p-2.5">
                    <p className="text-[11px] font-semibold uppercase tracking-wide text-ink-muted">
                      Proposed video
                    </p>
                    <div className="mt-1.5">
                      <VideoBlock
                        video={item.proposed_video}
                        emptyLabel="No verified alternative yet"
                      />
                    </div>
                  </div>
                </div>

                <dl className="mt-3 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
                  <Detail label="Audio evidence">
                    <span className="font-medium">{fmt(audio.status)}</span>
                    {" · "}LUFS {fmt(audio.integrated_lufs ?? audioMetrics.integrated_lufs)}
                    {" · "}SNR {fmt(audio.snr_db ?? audioMetrics.snr_db)} dB
                    {failedChecks.length > 0 && (
                      <span className="mt-1 flex flex-wrap gap-1">
                        {failedChecks.map((check) => (
                          <Badge key={check} tone="rose">{check}</Badge>
                        ))}
                      </span>
                    )}
                  </Detail>

                  <Detail label="Visual evidence">
                    <span className="font-medium">{fmt(visual.status)}</span>
                    {" · "}OCR{" "}
                    {fmt(visual.ocr_confidence_median ?? visualMetrics.ocr_confidence_median, 2)}
                    {" · "}Sharpness{" "}
                    {fmt(visual.sharpness_median ?? visualMetrics.sharpness_median, 2)}
                    {" · "}Unreadable:{" "}
                    {typeof (visual.unreadable ?? visual.unreadable_teaching_material) === "boolean"
                      ? (visual.unreadable ?? visual.unreadable_teaching_material) ? "yes" : "no"
                      : "—"}
                  </Detail>

                  <Detail label="Academic relevance">
                    <span className="font-medium">{fmt(academic.status)}</span>
                    {" · "}Score {fmt(academic.score, 2)}
                    {academic.reason ? ` · ${String(academic.reason)}` : ""}
                  </Detail>

                  <Detail label="Teaching quality">
                    <span className="font-medium">{fmt(teaching.status)}</span>
                    {" · "}Total {fmt(teaching.total_score, 1)}
                    {teaching.reason ? ` · ${String(teaching.reason)}` : ""}
                    {dimensionEntries.length > 0 && (
                      <span className="mt-1 flex flex-wrap gap-1">
                        {dimensionEntries.map(([name, value]) => (
                          <Badge key={name}>
                            {name.replace(/_/g, " ")}: {fmt(asRecord(value).score ?? value, 1)}
                          </Badge>
                        ))}
                      </span>
                    )}
                  </Detail>

                  <Detail label="Verification confidence">
                    <Badge
                      tone={
                        (hasExistingEvidence ? String(existingEvidence.verification_confidence || "") : item.verification_confidence) === "high"
                          ? "green"
                          : (hasExistingEvidence ? String(existingEvidence.verification_confidence || "") : item.verification_confidence) === "low"
                            ? "rose"
                            : "amber"
                      }
                    >
                      {String(
                        (hasExistingEvidence
                          ? existingEvidence.verification_confidence
                          : item.verification_confidence) || "unknown"
                      )}
                    </Badge>
                    {hasExistingEvidence && (
                      <span className="ml-2">
                        Proposed: {fmt(item.verification_confidence)}
                      </span>
                    )}
                  </Detail>

                  <Detail label="Unresolved checks">
                    {unresolved.length === 0 ? (
                      "None"
                    ) : (
                      <span className="flex flex-wrap gap-1">
                        {unresolved.map((check) => (
                          <Badge key={check} tone="amber">{check}</Badge>
                        ))}
                      </span>
                    )}
                  </Detail>

                  <Detail label="Rejection reasons">
                    {rejectionReasons.length === 0 ? (
                      "None"
                    ) : (
                      <ul className="list-disc space-y-0.5 pl-4">
                        {rejectionReasons.map((reason) => (
                          <li key={reason}>{reason}</li>
                        ))}
                      </ul>
                    )}
                  </Detail>

                  {item.review_note && (
                    <Detail label="Review note">{item.review_note}</Detail>
                  )}
                </dl>

                {proposedEvidence && Object.keys(proposedEvidence).length > 0 && (
                  <dl className="mt-3 grid gap-3 rounded-md border border-line-subtle bg-surface/40 p-2.5 sm:grid-cols-2 lg:grid-cols-3">
                    <Detail label="Proposed audio evidence">
                      <span className="font-medium">{fmt(proposedAudio.status)}</span>
                      {" · "}LUFS{" "}
                      {fmt(proposedAudio.integrated_lufs ?? asRecord(proposedAudio.metrics).integrated_lufs)}
                      {" · "}SNR{" "}
                      {fmt(proposedAudio.snr_db ?? asRecord(proposedAudio.metrics).snr_db)} dB
                    </Detail>
                    <Detail label="Proposed visual evidence">
                      <span className="font-medium">{fmt(proposedVisual.status)}</span>
                      {" · "}OCR{" "}
                      {fmt(proposedVisual.ocr_confidence_median ?? asRecord(proposedVisual.metrics).ocr_confidence_median, 2)}
                      {" · "}Sharpness{" "}
                      {fmt(proposedVisual.sharpness_median ?? asRecord(proposedVisual.metrics).sharpness_median, 2)}
                    </Detail>
                    <Detail label="Proposed academic relevance">
                      <span className="font-medium">{fmt(proposedAcademic.status)}</span>
                      {" · "}Score {fmt(proposedAcademic.score, 2)}
                      {proposedAcademic.reason ? ` · ${String(proposedAcademic.reason)}` : ""}
                    </Detail>
                  </dl>
                )}

                {candidates.length > 0 && (
                  <div className="mt-3">
                    <p className="text-[11px] font-semibold uppercase tracking-wide text-ink-muted">
                      Evaluated alternatives ({candidates.length})
                    </p>
                    <ul className="mt-1.5 space-y-1.5">
                      {candidates.map((candidate, candidateIndex) => (
                        <li
                          key={candidate.video_id || `candidate-${candidateIndex}`}
                          className="rounded-md border border-line-subtle bg-paper p-2 text-[12px]"
                        >
                          <div className="flex flex-wrap items-center gap-1.5">
                            <Badge
                              tone={
                                candidate.status === "recommended"
                                  ? "green"
                                  : candidate.status === "rejected"
                                    ? "rose"
                                    : "amber"
                              }
                            >
                              {candidate.status || "unknown"}
                            </Badge>
                            <span className="font-medium text-ink">
                              {candidate.title || candidate.video_id || "Untitled"}
                            </span>
                            <span className="text-ink-muted">
                              {candidate.channel || "Unknown channel"}
                            </span>
                            <span className="text-ink-secondary">
                              score {fmt(candidate.total_score, 1)}
                            </span>
                            {candidate.video_id && (
                              <a
                                href={candidate.url || `https://www.youtube.com/watch?v=${candidate.video_id}`}
                                target="_blank"
                                rel="noreferrer"
                                className="text-indigo-600 hover:underline"
                              >
                                {candidate.video_id}
                              </a>
                            )}
                          </div>
                          <p className="mt-1 text-[11px] text-ink-muted">
                            audio {fmt(candidate.audio_status)} · visual{" "}
                            {fmt(candidate.visual_status)} · academic{" "}
                            {fmt(asRecord(candidate.academic_relevance).status)} · transcript{" "}
                            {fmt(candidate.transcript_word_count)} words
                            {candidate.discovery_source ? ` · source ${candidate.discovery_source}` : ""}
                          </p>
                          {asStringList(candidate.mandatory_rejections).length > 0 && (
                            <p className="mt-1 text-[11px] text-rose-700">
                              Rejections: {asStringList(candidate.mandatory_rejections).join(", ")}
                            </p>
                          )}
                        </li>
                      ))}
                    </ul>
                  </div>
                )}

                {discoveryErrors.length > 0 && (
                  <p className="mt-2 text-[11px] text-amber-700">
                    Discovery notes: {discoveryErrors.join(" | ")}
                  </p>
                )}
              </Card>
            );
          })}
        </div>
      )}
    </section>
  );
}
