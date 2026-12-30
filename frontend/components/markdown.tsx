"use client";

import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import remarkMath from "remark-math";
import rehypeKatex from "rehype-katex";
import { normalizeMath } from "@/lib/markdown";

export function Markdown({ children, className }: { children: string; className?: string }) {
  return (
    <div className={`prose-exam min-w-0 max-w-full ${className || ""}`}>
      <ReactMarkdown
        remarkPlugins={[remarkGfm, remarkMath]}
        rehypePlugins={[rehypeKatex]}
      >
        {normalizeMath(children)}
      </ReactMarkdown>
    </div>
  );
}
