/** Shared, defensive formatting for the centralized subject metrics payload.
 *
 * Backend sources of truth:
 * - `me.subject_progress` / `me.dashboard`: `completed_unique`, `total_unique`, `percentage`
 * - `study.subject_analysis`: `unique_concepts` (`distinct_concepts` alias), `semantic_clusters`
 *
 * These helpers keep dashboard and subject workspace on the same definitions and
 * guarantee a finite percentage (0.0% rather than NaN) and no "0 of 0" when data exists.
 */

export interface SubjectProgress {
  completed_unique: number;
  total_unique: number;
  percentage: number;
}

interface ConceptAnalysis {
  unique_concepts?: number;
  distinct_concepts?: number;
  semantic_clusters?: number;
}

function safeCount(value: unknown): number {
  return typeof value === "number" && Number.isFinite(value) && value > 0 ? value : 0;
}

/** Canonical unique-concept total from `/subjects/{id}/analysis`. */
export function uniqueConceptCount(analysis?: ConceptAnalysis | null): number {
  if (!analysis) return 0;
  return safeCount(analysis.unique_concepts)
    || safeCount(analysis.distinct_concepts)
    || safeCount(analysis.semantic_clusters);
}

/** Normalize user progress, using real analysis totals when progress is unavailable. */
export function normalizeProgress(
  progress?: Partial<SubjectProgress> | null,
  fallbackTotal = 0
): SubjectProgress {
  const total_unique = Math.max(safeCount(progress?.total_unique), safeCount(fallbackTotal));
  const completed_unique = Math.min(safeCount(progress?.completed_unique), total_unique);
  const percentage = total_unique > 0
    ? Math.min(100, Math.round((completed_unique / total_unique) * 1000) / 10)
    : 0.0;
  return { completed_unique, total_unique, percentage };
}

export function formatPercentage(percentage: number): string {
  const value = typeof percentage === "number" && Number.isFinite(percentage) ? percentage : 0;
  return `${Math.max(0, Math.min(100, value)).toFixed(1)}%`;
}

/** Never renders "0 of 0" when a subject has question-based concepts. */
export function formatUniqueProgress(progress: SubjectProgress): string {
  if (progress.total_unique <= 0) return "No question-based progress yet";
  return `${progress.completed_unique} of ${progress.total_unique} unique concepts`;
}
