"use client";

import { API_URL } from "@/lib/api";
import { Markdown } from "@/components/markdown";
import type { QuestionFigure } from "@/lib/types";

export function QuestionSnippet({
  text,
  figures,
  className = "mt-2 text-sm leading-6",
}: {
  text: string;
  figures?: QuestionFigure[] | null;
  className?: string;
}) {
  const snippet = figures?.find((figure) => figure.kind === "snippet");
  if (!snippet) {
    return <Markdown className={className}>{text}</Markdown>;
  }
  const src = /^https?:\/\//.test(snippet.file_path)
    ? snippet.file_path
    : `${API_URL}${snippet.file_path}`;
  return (
    <figure className="mt-2">
      <img
        src={src}
        alt={text}
        loading="lazy"
        className="w-full rounded-md border border-line bg-white"
      />
      <details className="mt-1.5 text-[12px] leading-5 text-ink-muted">
        <summary className="cursor-pointer select-none">OCR text</summary>
        <p className="mt-1 whitespace-pre-wrap">{text}</p>
      </details>
    </figure>
  );
}
