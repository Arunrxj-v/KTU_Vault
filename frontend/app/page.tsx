"use client";

import { useEffect } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { ArrowUpRight } from "lucide-react";
import { useAuth } from "@/components/providers";

const workspace = [
  ["01", "Module notes", "Syllabus-ordered, module by module"],
  ["02", "Video classes", "Linked lectures for the subject"],
  ["03", "Previous papers", "Original PYQs, question by question, with marks"],
  ["04", "Answers", "Written to the marks, labelled AI-assisted"],
];

const method = [
  ["01", "Set your context", "Pick your scheme, semester and subjects — regular or supply backlog."],
  ["02", "Study a subject", "Open its notes, classes and past papers in one workspace."],
  ["03", "Keep track", "Mark questions done, bookmark the hard ones, revise before the exam."],
];

export default function LandingPage() {
  const router = useRouter();
  const { user, loading } = useAuth();

  useEffect(() => {
    if (!loading && user) router.replace("/dashboard");
  }, [loading, user, router]);

  if (!loading && user) return null;

  return (
    <div className="bg-[var(--lp-bg)] text-[var(--lp-ink)]">
      {/* Hero */}
      <section className="relative border-b border-[var(--lp-line)]">
        <div
          aria-hidden
          className="pointer-events-none absolute inset-0 opacity-[0.35] dark:opacity-[0.7]"
          style={{
            backgroundImage:
              "linear-gradient(to right, var(--lp-grid) 1px, transparent 1px), linear-gradient(to bottom, var(--lp-grid) 1px, transparent 1px)",
            backgroundSize: "72px 72px",
            maskImage: "linear-gradient(to bottom, black, transparent 85%)",
          }}
        />
        <div className="relative mx-auto grid max-w-6xl gap-12 px-5 pb-20 pt-16 sm:px-8 sm:pt-24 lg:grid-cols-[1.15fr_0.85fr] lg:items-start lg:gap-16 lg:pb-28">
          <div>
            <p className="font-mono text-[11px] uppercase tracking-[0.22em] text-[var(--lp-faint)]">
              KTU Vault · A study archive for B.Tech exams
            </p>

            <h1 className="mt-7 font-serif text-[2.75rem] font-medium leading-[1.06] tracking-[-0.025em] sm:text-[3.75rem] lg:text-[4.1rem]">
              Past KTU papers,
              <br />
              <span className="italic text-[var(--lp-accent)]">broken into questions</span>
              <br />
              you can study.
            </h1>

            <p className="mt-7 max-w-lg text-[15px] leading-7 text-[var(--lp-body)] sm:text-base">
              Module-wise notes, video classes, previous-year question papers and
              marks-matched answers — organised by your scheme, semester and subject.
              For regular study and for supply backlogs.
            </p>

            <div className="mt-9 flex flex-wrap items-center gap-5">
              <Link
                href="/login"
                className="inline-flex h-12 items-center gap-2 rounded-sm bg-[var(--lp-btn-bg)] px-6 text-sm font-medium text-[var(--lp-btn-text)] transition-opacity hover:opacity-85"
              >
                Sign in with Google
                <ArrowUpRight className="h-4 w-4" />
              </Link>
              <span className="font-mono text-[11px] uppercase tracking-[0.12em] text-[var(--lp-faint)]">
                Free · syncs across devices
              </span>
            </div>

            <div className="mt-14 border-t border-[var(--lp-line)] pt-5">
              <p className="font-mono text-[11px] uppercase tracking-[0.16em] text-[var(--lp-faint)]">
                Inside every subject
              </p>
              <div className="mt-4 flex flex-wrap gap-x-6 gap-y-2 text-sm text-[var(--lp-ink)]">
                <span>2016 · 2019 · 2024 schemes</span>
                <span aria-hidden>·</span>
                <span>PYQs with original snippets</span>
                <span aria-hidden>·</span>
                <span>Progress &amp; bookmarks</span>
              </div>
            </div>
          </div>

          {/* Specimen sheet */}
          <aside className="border border-[var(--lp-line)] bg-[var(--lp-panel)] shadow-[12px_12px_0_var(--lp-shadow)]">
            <div className="flex items-center justify-between border-b border-[var(--lp-line)] px-5 py-3.5">
              <span className="font-mono text-[10px] uppercase tracking-[0.18em] text-[var(--lp-faint)]">
                Subject workspace
              </span>
              <span className="h-2 w-2 rounded-full bg-[var(--lp-accent)]" />
            </div>
            <div className="px-5 py-4 font-mono text-[11px] text-[var(--lp-faint)]">
              Scheme / Semester / Subject
            </div>
            <div className="border-t border-[var(--lp-line)]">
              {workspace.map(([num, title, detail]) => (
                <div
                  key={num}
                  className="flex items-baseline gap-4 border-b border-[var(--lp-line)] px-5 py-4 last:border-b-0"
                >
                  <span className="font-mono text-[11px] text-[var(--lp-accent)]">{num}</span>
                  <div>
                    <p className="text-sm font-medium text-[var(--lp-ink)]">{title}</p>
                    <p className="mt-0.5 text-xs leading-5 text-[var(--lp-muted)]">{detail}</p>
                  </div>
                </div>
              ))}
            </div>
            <div className="border-t border-[var(--lp-line)] bg-[var(--lp-panel-foot)] px-5 py-3 font-mono text-[10px] uppercase tracking-[0.14em] text-[var(--lp-muted)]">
              Mark done · Bookmark · Revise
            </div>
          </aside>
        </div>
      </section>

      {/* Method */}
      <section className="mx-auto max-w-6xl px-5 py-16 sm:px-8 sm:py-20">
        <p className="font-mono text-[11px] uppercase tracking-[0.22em] text-[var(--lp-faint)]">
          How it works
        </p>
        <div className="mt-8 divide-y divide-[var(--lp-line)] border-y border-[var(--lp-line)]">
          {method.map(([num, title, detail]) => (
            <div
              key={num}
              className="grid gap-2 py-5 sm:grid-cols-[60px_220px_1fr] sm:items-baseline sm:gap-6"
            >
              <span className="font-mono text-xs text-[var(--lp-accent)]">{num}</span>
              <h2 className="text-base font-medium text-[var(--lp-ink)]">{title}</h2>
              <p className="text-sm leading-6 text-[var(--lp-body)]">{detail}</p>
            </div>
          ))}
        </div>

        <p className="mt-10 max-w-2xl text-xs leading-6 text-[var(--lp-faint)]">
          Papers come from public KTU archives. Answers are AI-assisted study material,
          not official answer keys. KTU Vault is not affiliated with KTU.
        </p>
      </section>
    </div>
  );
}
