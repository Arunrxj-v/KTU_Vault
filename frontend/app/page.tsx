import Link from "next/link";
import {
  ArrowRight, BookOpen, Check, FileText, GraduationCap, Layers, Play, Search,
} from "lucide-react";
import { ResourceLinks, SearchForm, StructuredData } from "@/components/academic";
import { BRAND } from "@/lib/brand";
import { pageMetadata, publicFetch, publicOrigin, type ResourceLink } from "@/lib/public";

const description =
  "KTU Mate brings video classes, module-wise notes and previous year questions with answers into one focused study workspace for APJ Abdul Kalam Technological University students.";

export const generateMetadata = () => pageMetadata(BRAND.name, description, "/");

type Coverage = {
  links: ResourceLink[];
  subjects: number;
  papers: number;
  branches: number;
  semesters: number;
};

const steps = [
  { number: "01", title: "Open your subject", text: "Choose your scheme, branch and semester." },
  { number: "02", title: "Learn the module", text: "Watch the concept, then revise the notes." },
  { number: "03", title: "Practise the paper", text: "Attempt real KTU questions with answers." },
];

function FeatureVisualVideo() {
  return (
    <div className="relative mt-8 overflow-hidden rounded-2xl border border-white/10 bg-[#0B162B] p-4 sm:p-5">
      <div className="flex items-center justify-between text-[10px] font-semibold uppercase tracking-[0.18em] text-slate-400">
        <span>Video class</span>
        <span className="rounded-full border border-white/10 px-2 py-0.5 text-[10px] normal-case tracking-normal text-slate-300">Concept</span>
      </div>
      <div className="relative mt-4 flex aspect-[16/7] items-center justify-center overflow-hidden rounded-xl border border-white/10 bg-[radial-gradient(circle_at_30%_20%,rgba(37,99,235,0.38),transparent_55%),linear-gradient(135deg,#12233F,#0B162B)]">
        <span className="absolute left-5 top-4 text-[11px] text-blue-100/80">Distributed systems · Module 2</span>
        <span className="flex size-12 items-center justify-center rounded-full bg-blue-500 text-white shadow-lg shadow-blue-950/40 transition-transform duration-300 group-hover:scale-105">
          <Play className="ml-0.5 size-5 fill-current" aria-hidden />
        </span>
        <span className="absolute bottom-4 left-5 right-5 h-1 overflow-hidden rounded-full bg-white/10">
          <span className="block h-full w-[42%] rounded-full bg-blue-400" />
        </span>
      </div>
      <p className="mt-4 text-sm font-medium text-white">Load balancing in a distributed environment</p>
      <p className="mt-1 text-xs text-slate-400">Start with the idea. Finish with the exam answer.</p>
    </div>
  );
}

function FeatureVisualNotes() {
  return (
    <div className="mt-5 rounded-xl border border-line-subtle bg-surface p-4">
      <div className="flex items-center gap-2 text-[10px] font-semibold uppercase tracking-[0.16em] text-ink-muted">
        <BookOpen className="size-3.5 text-link" aria-hidden /> Module 3 · Revision notes
      </div>
      <div className="mt-3 space-y-2">
        <div className="h-1.5 w-[86%] rounded-full bg-line-strong/70" />
        <div className="h-1.5 w-full rounded-full bg-line" />
        <div className="h-1.5 w-[67%] rounded-full bg-line" />
      </div>
      <div className="mt-4 flex gap-1.5">
        <span className="rounded-md bg-paper px-2 py-1 text-[10px] font-medium text-ink-secondary shadow-sm">Key idea</span>
        <span className="rounded-md bg-paper px-2 py-1 text-[10px] font-medium text-ink-secondary shadow-sm">Formula</span>
        <span className="rounded-md bg-paper px-2 py-1 text-[10px] font-medium text-ink-secondary shadow-sm">Summary</span>
      </div>
    </div>
  );
}

function FeatureVisualQuestions() {
  return (
    <div className="mt-5 rounded-xl border border-line-subtle bg-surface p-4">
      <div className="flex items-center justify-between gap-2">
        <span className="text-[10px] font-semibold uppercase tracking-[0.16em] text-ink-muted">Previous year question</span>
        <span className="inline-flex items-center gap-1 rounded-full bg-okay-bg px-2 py-0.5 text-[10px] font-semibold text-okay-text">
          <Check className="size-2.5" aria-hidden /> Answered
        </span>
      </div>
      <p className="mt-3 text-[13px] font-medium leading-5 text-ink">Explain the working of a token-based mutual exclusion algorithm.</p>
      <div className="mt-3 flex items-center gap-2 text-[11px] text-ink-muted">
        <FileText className="size-3.5" aria-hidden /> Dec 2024 · 8 marks
      </div>
    </div>
  );
}

export default async function Home() {
  const coverage = await publicFetch<Coverage>("/api/public/home").catch(() => null);
  const origin = publicOrigin();
  const hasCatalog = Boolean(coverage?.links.length);

  return (
    <>
      {origin && (
        <StructuredData data={{ "@context": "https://schema.org", "@graph": [
          { "@type": "Organization", name: BRAND.name, url: origin },
          { "@type": "WebSite", name: BRAND.name, url: origin, inLanguage: "en-IN" },
        ] }} />
      )}

      {/* Hero */}
      <section className="relative isolate overflow-hidden bg-[#080F1C] text-white">
        <div aria-hidden className="hero-grid absolute inset-0 opacity-80" />
        <div aria-hidden className="absolute -right-48 -top-52 size-[34rem] rounded-full bg-blue-600/20 blur-[110px]" />
        <div aria-hidden className="absolute -bottom-64 left-1/3 size-[30rem] rounded-full bg-sky-500/10 blur-[110px]" />
        <div className="relative mx-auto grid max-w-6xl gap-14 px-4 pb-20 pt-14 sm:px-8 sm:pt-20 lg:grid-cols-[1.12fr_0.88fr] lg:items-center lg:pb-24 lg:pt-20">
          <div>
            <p className="inline-flex items-center gap-2 rounded-full border border-white/15 bg-white/[0.06] px-3 py-1.5 text-[10px] font-semibold uppercase tracking-[0.16em] text-blue-100">
              <span className="size-1.5 rounded-full bg-blue-400" aria-hidden />
              KTU 2019 Scheme · Regular &amp; Supplementary
            </p>
            <h1 className="mt-7 max-w-[19ch] text-balance text-[2.35rem] font-semibold leading-[1.06] tracking-[-0.04em] text-white sm:text-5xl lg:text-[3.55rem]">
              Video classes, module-wise notes, and previous year questions{" "}
              <span className="text-blue-300">with answers.</span>
            </h1>
            <p className="mt-6 max-w-xl text-[15px] leading-7 text-slate-300 sm:text-base">
              One focused study workspace for KTU students. Learn the concept, revise the module, then practise
              the exact questions your exam asks.
            </p>
            <div className="mt-8 max-w-xl">
              <SearchForm />
            </div>
            <div className="mt-5 flex flex-wrap items-center gap-3">
              <Link href="/subjects" className="inline-flex h-11 items-center gap-2 rounded-xl bg-white px-5 text-sm font-semibold text-[#0B1220] transition-colors hover:bg-blue-50">
                Start studying <ArrowRight className="size-4" aria-hidden />
              </Link>
              <Link href="/login" className="inline-flex h-11 items-center rounded-xl border border-white/20 px-5 text-sm font-medium text-white transition-colors hover:bg-white/[0.08]">
                Sign in to track progress
              </Link>
            </div>
            <p className="mt-6 flex flex-wrap items-center gap-x-4 gap-y-1 text-xs text-slate-400">
              <span className="inline-flex items-center gap-1.5"><Layers className="size-3.5" aria-hidden /> Every module in one place</span>
              <span className="inline-flex items-center gap-1.5"><Check className="size-3.5" aria-hidden /> Built around real KTU papers</span>
            </p>
          </div>

          {/* Study stack */}
          <div aria-hidden className="relative mx-auto hidden h-[410px] w-full max-w-[430px] lg:block">
            <div className="absolute right-0 top-0 w-[92%] rotate-[2deg] rounded-2xl border border-white/10 bg-[#0F1B30] p-4 shadow-2xl shadow-black/35">
              <div className="flex items-center justify-between text-[10px] font-semibold uppercase tracking-[0.18em] text-slate-400">
                <span>Video class</span>
                <span className="rounded-full border border-white/10 px-2 py-0.5 normal-case tracking-normal text-slate-300">Concept</span>
              </div>
              <div className="mt-3 flex aspect-[16/8] items-center justify-center rounded-xl border border-white/10 bg-[radial-gradient(circle_at_30%_20%,rgba(37,99,235,0.35),transparent_55%),linear-gradient(135deg,#12233F,#0B162B)]">
                <span className="flex size-11 items-center justify-center rounded-full bg-blue-500 text-white">
                  <Play className="ml-0.5 size-4 fill-current" />
                </span>
              </div>
              <p className="mt-3 text-sm font-medium text-white">Deadlock handling strategies</p>
              <div className="mt-3 h-1 overflow-hidden rounded-full bg-white/10">
                <span className="block h-full w-1/3 rounded-full bg-blue-400" />
              </div>
            </div>

            <div className="absolute left-0 top-[42%] w-[63%] -rotate-[3deg] rounded-2xl border border-line bg-paper p-4 text-ink shadow-2xl shadow-black/30">
              <div className="flex items-center gap-2 text-[10px] font-semibold uppercase tracking-[0.16em] text-ink-muted">
                <BookOpen className="size-3.5 text-link" /> Module-wise notes
              </div>
              <p className="mt-3 text-sm font-semibold">Memory management</p>
              <div className="mt-3 space-y-2">
                <div className="h-1.5 w-[88%] rounded-full bg-line-strong/60" />
                <div className="h-1.5 w-full rounded-full bg-line" />
                <div className="h-1.5 w-[64%] rounded-full bg-line" />
              </div>
            </div>

            <div className="absolute bottom-0 right-4 w-[78%] rotate-[1deg] rounded-2xl border border-white/10 bg-[#12213A] p-4 shadow-2xl shadow-black/35">
              <div className="flex items-center justify-between">
                <span className="text-[10px] font-semibold uppercase tracking-[0.16em] text-slate-400">PYQ · with answer</span>
                <span className="rounded-full bg-blue-400/20 px-2 py-0.5 text-[10px] font-semibold text-blue-200">Solved</span>
              </div>
              <p className="mt-3 text-sm font-medium leading-5 text-white">Compare Lamport&apos;s and Ricart–Agrawala&apos;s mutual exclusion algorithms.</p>
              <div className="mt-3 flex items-center gap-2 text-[11px] text-slate-400">
                <Check className="size-3.5 text-blue-300" /> 8 marks · KTU paper
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Feature cards */}
      <section className="border-b border-line bg-canvas">
        <div className="mx-auto max-w-6xl px-4 py-16 sm:px-8 sm:py-24">
          <div className="flex flex-col justify-between gap-5 md:flex-row md:items-end">
            <div>
              <p className="text-[11px] font-semibold uppercase tracking-[0.2em] text-link">Everything for the exam season</p>
              <h2 className="mt-3 max-w-2xl text-3xl font-semibold tracking-[-0.035em] sm:text-[2.6rem] sm:leading-[1.1]">
                One place to learn it, revise it, and answer it.
              </h2>
            </div>
            <p className="max-w-sm text-sm leading-6 text-ink-secondary">
              No scattered links or last-minute searching. Move from the concept to the answer, module by module.
            </p>
          </div>

          <div className="mt-10 grid gap-4 lg:grid-cols-12 lg:grid-rows-2">
            <article className="group rounded-2xl border border-line bg-paper p-6 transition-shadow duration-300 hover:shadow-card sm:p-8 lg:col-span-7 lg:row-span-2">
              <div className="flex items-start justify-between gap-4">
                <div>
                  <p className="text-[11px] font-semibold uppercase tracking-[0.18em] text-link">01 / Video classes</p>
                  <h3 className="mt-3 text-2xl font-semibold tracking-tight">Understand the concept first.</h3>
                  <p className="mt-3 max-w-md text-sm leading-6 text-ink-secondary">
                    Focused lessons tied to your syllabus, so you can move into notes and exam questions with the idea fresh in your head.
                  </p>
                </div>
                <span className="hidden size-10 shrink-0 items-center justify-center rounded-xl bg-blue-50 text-blue-700 sm:flex dark:bg-blue-950/50 dark:text-blue-300">
                  <Play className="ml-0.5 size-4 fill-current" aria-hidden />
                </span>
              </div>
              <FeatureVisualVideo />
            </article>

            <article className="rounded-2xl border border-line bg-paper p-6 transition-shadow duration-300 hover:shadow-card sm:p-7 lg:col-span-5">
              <p className="text-[11px] font-semibold uppercase tracking-[0.18em] text-link">02 / Module-wise notes</p>
              <h3 className="mt-3 text-xl font-semibold tracking-tight">Revise without re-reading everything.</h3>
              <p className="mt-2 text-sm leading-6 text-ink-secondary">
                Clear, structured notes for each module — the key idea, the method, and what to remember.
              </p>
              <FeatureVisualNotes />
            </article>

            <article className="rounded-2xl border border-line bg-paper p-6 transition-shadow duration-300 hover:shadow-card sm:p-7 lg:col-span-5">
              <p className="text-[11px] font-semibold uppercase tracking-[0.18em] text-link">03 / Previous year questions</p>
              <h3 className="mt-3 text-xl font-semibold tracking-tight">Practise the questions that actually appear.</h3>
              <p className="mt-2 text-sm leading-6 text-ink-secondary">
                Real KTU papers, organised by subject and module, with answers you can check your approach against.
              </p>
              <FeatureVisualQuestions />
            </article>
          </div>
        </div>
      </section>

      {/* Study loop */}
      <section className="mx-auto max-w-6xl px-4 py-16 sm:px-8 sm:py-20">
        <div className="grid gap-10 rounded-3xl border border-line bg-paper p-6 sm:p-10 lg:grid-cols-[0.8fr_1.2fr] lg:items-center">
          <div>
            <p className="text-[11px] font-semibold uppercase tracking-[0.2em] text-link">The study loop</p>
            <h2 className="mt-3 text-3xl font-semibold tracking-[-0.035em]">Learn. Revise. Practise.</h2>
            <p className="mt-4 max-w-sm text-sm leading-6 text-ink-secondary">
              A simple rhythm for regular and supplementary exams. Pick up where you left off, or start with the paper that is next.
            </p>
            <Link href="/subjects" className="mt-6 inline-flex items-center gap-2 text-sm font-semibold text-link hover:underline">
              Find your subject <ArrowRight className="size-4" aria-hidden />
            </Link>
          </div>
          <ol className="grid gap-6 sm:grid-cols-3">
            {steps.map((step) => (
              <li key={step.number} className="border-t border-line pt-4">
                <p className="font-mono text-[11px] text-link">{step.number}</p>
                <h3 className="mt-2 text-sm font-semibold text-ink">{step.title}</h3>
                <p className="mt-1 text-[13px] leading-5 text-ink-secondary">{step.text}</p>
              </li>
            ))}
          </ol>
        </div>
      </section>

      {/* Public catalog when it has approved content */}
      {hasCatalog && (
        <section className="mx-auto max-w-6xl space-y-5 px-4 pb-4 sm:px-8">
          <div>
            <p className="text-[11px] font-semibold uppercase tracking-[0.2em] text-link">Browse the catalog</p>
            <h2 className="mt-2 text-2xl font-semibold tracking-tight">Find your scheme</h2>
            <p className="mt-2 text-sm text-ink-secondary">
              {coverage?.subjects} subjects · {coverage?.papers} papers · {coverage?.branches} branch listings · {coverage?.semesters} semesters
            </p>
          </div>
          <ResourceLinks links={coverage?.links ?? []} />
        </section>
      )}

      {/* Closing CTA */}
      <section className="mx-auto max-w-6xl px-4 pb-20 pt-2 sm:px-8">
        <div className="relative isolate overflow-hidden rounded-3xl bg-[#0B1B36] px-6 py-10 text-white sm:px-10 sm:py-12">
          <div aria-hidden className="absolute -right-24 -top-32 size-80 rounded-full bg-blue-500/20 blur-[90px]" />
          <div className="relative flex flex-col justify-between gap-8 md:flex-row md:items-center">
            <div className="max-w-xl">
              <p className="flex items-center gap-2 text-[11px] font-semibold uppercase tracking-[0.2em] text-blue-200">
                <GraduationCap className="size-4" aria-hidden /> Your semester, sorted
              </p>
              <h2 className="mt-3 text-2xl font-semibold tracking-[-0.03em] sm:text-3xl">
                Start with the subject on your timetable.
              </h2>
              <p className="mt-3 text-sm leading-6 text-slate-300">
                Open a subject to see its papers, notes and questions. Sign in to save progress and build a revision plan.
              </p>
            </div>
            <div className="flex shrink-0 flex-wrap gap-3">
              <Link href="/subjects" className="inline-flex h-11 items-center gap-2 rounded-xl bg-white px-5 text-sm font-semibold text-[#0B1220] transition-colors hover:bg-blue-50">
                Browse subjects <ArrowRight className="size-4" aria-hidden />
              </Link>
              <Link href="/search" className="inline-flex h-11 items-center gap-2 rounded-xl border border-white/20 px-5 text-sm font-medium text-white transition-colors hover:bg-white/[0.08]">
                <Search className="size-4" aria-hidden /> Search resources
              </Link>
            </div>
          </div>
        </div>
      </section>
    </>
  );
}
