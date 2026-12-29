/** Runtime checks for the shared frontend metric formatters (no browser needed).
 * Run: npm run check:metrics
 */
import assert from "node:assert/strict";
import {
  formatPercentage,
  formatUniqueProgress,
  normalizeProgress,
  uniqueConceptCount,
} from "../lib/metrics.ts";

// Empty data: never NaN, never "0 of 0" in a rendered progress label.
const empty = normalizeProgress({ completed_unique: 0, total_unique: 0, percentage: NaN });
assert.equal(empty.percentage, 0.0);
assert.equal(formatPercentage(empty.percentage), "0.0%");
assert.equal(formatUniqueProgress(empty), "No question-based progress yet");

// Centralized analysis total used when progress data is not loaded / subject not selected.
const analysisOnly = normalizeProgress(null, 42);
assert.equal(analysisOnly.total_unique, 42);
assert.equal(analysisOnly.completed_unique, 0);
assert.equal(formatPercentage(analysisOnly.percentage), "0.0%");
assert.equal(formatUniqueProgress(analysisOnly), "0 of 42 unique concepts");

// Real progress matches the backend definition (completed / total * 100, 1 dp).
const partial = normalizeProgress({ completed_unique: 2, total_unique: 42, percentage: 4.8 });
assert.equal(partial.percentage, 4.8);
assert.equal(formatUniqueProgress(partial), "2 of 42 unique concepts");
assert.equal(formatPercentage(partial.percentage), "4.8%");

// Canonical unique_concepts wins over alias; alias still works as a fallback.
assert.equal(uniqueConceptCount({ unique_concepts: 42, distinct_concepts: 92, semantic_clusters: 42 }), 42);
assert.equal(uniqueConceptCount({ distinct_concepts: 42 }), 42);
assert.equal(uniqueConceptCount(null), 0);

// Invalid or out-of-range values are clamped instead of producing NaN or >100%.
const clamped = normalizeProgress({ completed_unique: 50, total_unique: 42, percentage: 119 }, 42);
assert.equal(clamped.completed_unique, 42);
assert.equal(clamped.percentage, 100.0);
const invalid = normalizeProgress({ completed_unique: NaN, total_unique: undefined, percentage: undefined }, 42);
assert.equal(formatPercentage(invalid.percentage), "0.0%");
assert.equal(formatUniqueProgress(invalid), "0 of 42 unique concepts");

console.log("frontend metric helpers: 7 assertions passed");
