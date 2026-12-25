export interface Scheme {
  id: number;
  code: string;
  name: string;
  description?: string | null;
  is_active: boolean;
  branch_count: number;
  subject_count: number;
}

export interface Branch {
  id: number;
  code: string;
  name: string;
  short_name?: string | null;
  verification_status: string;
  subject_count?: number;
}

export interface Semester {
  id: number;
  number: number;
}

export interface SubjectSummary {
  id: number;
  code: string;
  name: string;
  credits?: number | null;
  category?: string | null;
  semester?: number | null;
  branch_id?: number | null;
  latest_exam?: string | null;
  latest_paper_id?: number | null;
  recent_sessions?: string[];
  paper_count: number;
  supplementary_paper_count: number;
  question_count: number;
  syllabus_available: boolean;
  note_count?: number;
}

export interface User {
  id: number;
  email: string;
  name: string;
  avatar_url?: string | null;
  role: "student" | "admin";
  onboarding_completed: boolean;
  preferred_scheme_id?: number | null;
  preferred_branch_id?: number | null;
  preferred_semester?: number | null;
}

export interface InlineAnswer {
  id: number;
  content_md: string;
  provider: string;
  model?: string | null;
  quality_status: string;
  review_status: string;
  references: { kind?: string; title?: string; url?: string }[];
  generated_at: string;
  is_official: boolean;
  notice: string;
}

export interface QuestionItem {
  id: number;
  paper_id: number;
  exam_year: number;
  exam_month: string;
  exam_type: string;
  section?: string | null;
  question_number: string;
  subquestion?: string | null;
  choice_group?: string | null;
  question_text: string;
  marks?: number | null;
  module?: number | null;
  topic?: string | null;
  question_type?: string | null;
  figures?: QuestionFigure[];
  verification_status: string;
  review_flags: string[];
  answer_available: boolean;
  answer_quality?: string | null;
  answer?: InlineAnswer | null;
  user_progress?: string | null;
  bookmarked: boolean;
  revision?: { due_at: string; status: string; repetitions: number } | null;
  history?: {
    appearances: number;
    importance_score: number;
    years?: number[];
    evidence?: Record<string, unknown>;
  } | null;
}

export interface QuestionFigure {
  id: number;
  file_path: string;
  caption?: string | null;
  kind: string;
}

export interface QuestionPage {
  total: number;
  limit: number;
  offset: number;
  items: QuestionItem[];
}

export interface AnswerPayload {
  id: number;
  content_md: string;
  provider: string;
  model?: string | null;
  quality_status: string;
  review_status: string;
  is_official: boolean;
  references: { kind?: string; title?: string; url?: string }[];
  generated_at: string;
  notice: string;
}

import type { SubjectProgress } from "@/lib/metrics";

export interface Dashboard {
  user: { id: number; name: string; email: string; avatar_url?: string | null };
  scheme?: { id: number; code: string; name: string } | null;
  branch_id?: number | null;
  semester?: number | null;
  scope?: "backlog" | "regular";
  overall: SubjectProgress;
  subjects: {
    id: number;
    code: string;
    name: string;
    semester?: number | null;
    in_backlog?: boolean;
    progress: SubjectProgress;
    note_count?: number;
    class_count?: number;
    has_predicted: boolean;
    continue_question_id?: number | null;
  }[];
  recently_studied: { question_id: number; status: string; updated_at: string; question_text: string }[];
  bookmark_count: number;
  revision_count: number;
  upcoming_exams: { date?: string; subject?: string }[];
  upcoming_exams_note: string;
}

export interface PaperSummary {
  id: number;
  exam_year: number;
  exam_month: string;
  exam_type: string;
  duration_minutes?: number | null;
  max_marks?: number | null;
  question_count: number;
  verification_status: string;
  source_document_id: number;
  pdf_available?: boolean;
}

export interface ModuleNote {
  id: number;
  module?: number | null;
  kind: "generated" | "collected";
  resource_kind: "module_notes" | "module_notes_combined" | "previous_year_questions" | "unclassified";
  modules_covered?: number[];
  source_organization: string;
  verification_status: string;
  page_count?: number | null;
  size_bytes?: number | null;
  downloaded_at?: string | null;
  filename: string;
  mime_type?: string;
  viewable?: boolean;
  view_url: string;
  download_url: string;
}

export interface SubjectClassVideo {
  title: string;
  url: string;
  channel?: string;
  score?: number;
}

export interface SubjectClassModule {
  module: number;
  videos: SubjectClassVideo[];
}

export interface SubjectClasses {
  code: string;
  url?: string | null;
  title?: string | null;
  channel?: string | null;
  confidence: string;
  modules?: SubjectClassModule[];
  fallback_url: string;
}

export interface RecentPaper {
  paper_id: number;
  subject_id: number;
  subject_code: string;
  subject_name: string;
  exam_year?: number | null;
  exam_month?: string | null;
  exam_type: string;
  max_marks?: number | null;
  duration_minutes?: number | null;
  question_count: number;
  verification_status: string;
  pdf_available?: boolean;
}

export interface ModuleItem {
  id: number;
  number: number;
  title?: string | null;
  content: string;
  hours?: number | null;
  question_count: number;
  topics: { id: number; name: string; slug: string }[];
}

export interface SyllabusPayload {
  id: number;
  official_url?: string | null;
  course_objectives?: string | null;
  course_outcomes?: string | null;
  prerequisites?: string | null;
  assessment_pattern?: string | null;
  exam_pattern?: string | null;
  textbooks?: string | null;
  reference_books?: string | null;
  modules: ModuleItem[];
}

export interface ImportantItem {
  cluster_id: number;
  label: string;
  question_id: number;
  question_text: string;
  figures?: QuestionFigure[];
  marks?: number | null;
  module?: number | null;
  topic?: string | null;
  appearances: number;
  importance_score: number;
  evidence?: { statement?: string; appeared_in?: string[] } | null;
  answer_available: boolean;
}

export interface ImportantPayload {
  high: ImportantItem[];
  medium: ImportantItem[];
  lower: ImportantItem[];
  note: string;
}

export interface PredictedQuestion {
  id: number;
  question_number?: string | null;
  section?: string | null;
  question_text: string;
  marks?: number | null;
  module?: number | null;
  topic?: string | null;
  importance_score?: number | null;
  evidence?: Record<string, unknown> | null;
  reason?: string | null;
  related_question_ids: number[];
  answer_available: boolean;
  answer?: {
    id: number;
    content_md: string;
    provider: string;
    model?: string | null;
    quality_status: string;
    notice: string;
  } | null;
}

export interface PredictedPaper {
  id: number;
  set_label: string;
  generation: number;
  model?: string | null;
  generated_at: string;
  disclaimer: string;
  structure?: Record<string, unknown> | null;
  is_official: boolean;
  questions: PredictedQuestion[];
}

export interface MockExam {
  id: number;
  predicted_paper_id: number;
  time_limit_minutes: number;
  status: string;
}

export interface MockDetail {
  id: number;
  status: string;
  started_at: string;
  submitted_at?: string | null;
  time_limit_minutes: number;
  set_label: string;
  disclaimer: string;
  attempts: {
    id: number;
    predicted_question_id: number;
    question_number?: string | null;
    question_text: string;
    section?: string | null;
    marks?: number | null;
    module_number?: number | null;
    related_question_ids?: number[];
    answer_text?: string | null;
    marked_for_review: boolean;
    self_score?: number | null;
    ai_score?: number | null;
  }[];
}

export interface Analysis {
  paper_count: number;
  question_count: number;
  raw_questions: number;
  validated_questions: number;
  semantic_clusters: number;
  unique_concepts: number;
  distinct_concepts: number; // alias of unique_concepts from centralized metrics
  repeated_concepts: number;
  module_distribution: { module: number | null; questions: number }[];
  marks_distribution: { marks: number | null; questions: number }[];
  note: string;
}
