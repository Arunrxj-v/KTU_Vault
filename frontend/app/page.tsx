import Link from "next/link";
import {
  ArrowRight, BarChart3, BookOpen, Brain, CheckCircle2, FileText, GraduationCap,
  ListChecks, Search, ShieldCheck, Sparkles, Target,
} from "lucide-react";
import { Badge, Button, Card } from "@/components/ui";

const features = [
  {
    icon: FileText,
    title: "Real previous year questions",
    body: "Every supplementary paper is rendered as an interactive page with its original structure, marks, modules and internal choices.",
  },
  {
    icon: Brain,
    title: "Exam-oriented answers",
    body: "Answers are generated to match KTU marking depth: definitions for 3 marks, derivations and worked examples for 9 and 14.",
  },
  {
    icon: BarChart3,
    title: "Historical pattern analysis",
    body: "Semantic clustering and explainable importance scores built from actual supplementary examination history.",
  },
  {
    icon: Target,
    title: "Predicted practice papers",
    body: "Evidence-based Paper A / B / C sets derived from verified papers, module distribution and marks weightage.",
  },
  {
    icon: ListChecks,
    title: "Progress that persists",
    body: "Mark questions done, bookmark, schedule revision and see unique-concept progress across every device.",
  },
  {
    icon: Search,
    title: "Deep filtering",
    body: "Filter by year, session, module, marks, repetition, completion and revision status, or search the full text.",
  },
];

const steps = [
  { title: "Choose your scheme, branch and semester", body: "2016, 2019 and 2024 schemes with verified curriculum mappings." },
  { title: "Pick your backlog subjects", body: "Subjects show paper counts, question counts and syllabus availability upfront." },
  { title: "Study, practise and track", body: "Work through real questions, important concepts, predicted papers and mock exams." },
];

const faqs = [
  {
    q: "Are the question papers official KTU papers?",
    a: "The papers are historical KTU examination documents collected from public archives, with source URLs recorded for every file. They are not newly created or invented content, and the platform is not affiliated with KTU.",
  },
  {
    q: "Are the answers official answer keys?",
    a: "No. Unless a document is explicitly marked as an official KTU answer key, answers are AI-assisted study material and are labelled accordingly. Always cross-check with your syllabus and faculty.",
  },
  {
    q: "Do predicted papers guarantee what will appear?",
    a: "No. Predicted papers are practice sets built from historical evidence. They are not official papers and do not guarantee the contents of any future examination.",
  },
  {
    q: "How is progress calculated?",
    a: "Progress counts unique concepts, not repeated appearances of the same question, so a question repeated across five papers counts once.",
  },
];

const schemes = [
  { code: "2016", name: "2016 Scheme", note: "Pre-2019 regulation set" },
  { code: "2019", name: "2019 Scheme", note: "Full curriculum support" },
  { code: "2024", name: "2024 Scheme", note: "Newest regulation set" },
];

export default function LandingPage() {
  return (
    <div>
      {/* Hero */}
      <section className="relative overflow-hidden border-b border-slate-200 dark:border-slate-800">
        <div className="absolute inset-0 -z-10 bg-[radial-gradient(60%_50%_at_50%_0%,rgba(99,102,241,0.13),transparent)]" />
        <div className="mx-auto max-w-7xl px-4 py-20 sm:px-6 md:py-28">
          <div className="mx-auto max-w-3xl text-center">
            <Badge tone="indigo" className="mx-auto mb-5 px-3 py-1 text-xs">
              <GraduationCap className="h-3.5 w-3.5" /> Built for KTU supplementary examinations
            </Badge>
            <h1 className="text-4xl font-bold tracking-tight sm:text-5xl md:text-6xl">
              Clear Your Backlogs.
              <span className="block bg-gradient-to-r from-indigo-600 to-violet-600 bg-clip-text text-transparent">
                Move Forward.
              </span>
            </h1>
            <p className="mx-auto mt-5 max-w-2xl text-base leading-7 text-slate-600 dark:text-slate-300 sm:text-lg">
              Prepare smarter for KTU supplementary examinations with previous year questions,
              exam-oriented answers, official syllabi, predicted question papers, and
              personalized study tracking.
            </p>
            <div className="mt-8 flex flex-col items-center justify-center gap-3 sm:flex-row">
              <Link href="/login">
                <Button size="lg">
                  Continue with Google <ArrowRight className="h-4 w-4" />
                </Button>
              </Link>
              <Link href="#features">
                <Button size="lg" variant="outline">Explore the platform</Button>
              </Link>
            </div>
            <p className="mt-4 text-xs text-slate-500">
              Free to start · Your progress syncs across devices
            </p>
          </div>

          <div className="mx-auto mt-14 grid max-w-4xl gap-3 sm:grid-cols-3">
            {schemes.map((s) => (
              <Card key={s.code} className="flex items-center gap-3 p-4">
                <span className="flex h-10 w-10 items-center justify-center rounded-lg bg-indigo-50 text-sm font-bold text-indigo-600 dark:bg-indigo-950 dark:text-indigo-300">
                  {s.code}
                </span>
                <div>
                  <p className="text-sm font-semibold">{s.name}</p>
                  <p className="text-xs text-slate-500">{s.note}</p>
                </div>
              </Card>
            ))}
          </div>
        </div>
      </section>

      {/* Features */}
      <section id="features" className="mx-auto max-w-7xl px-4 py-16 sm:px-6 md:py-24">
        <div className="mx-auto max-w-2xl text-center">
          <h2 className="text-3xl font-bold tracking-tight">Everything a backlog preparation needs</h2>
          <p className="mt-3 text-slate-600 dark:text-slate-300">
            Not another generic notes site. Every feature is shaped around supplementary exams and
            the KTU answer-script format.
          </p>
        </div>
        <div className="mt-12 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
          {features.map((f) => (
            <Card key={f.title} className="p-6 transition-shadow hover:shadow-lg">
              <span className="flex h-11 w-11 items-center justify-center rounded-xl bg-indigo-50 text-indigo-600 dark:bg-indigo-950 dark:text-indigo-300">
                <f.icon className="h-5 w-5" />
              </span>
              <h3 className="mt-4 font-semibold">{f.title}</h3>
              <p className="mt-1.5 text-sm leading-6 text-slate-600 dark:text-slate-300">{f.body}</p>
            </Card>
          ))}
        </div>
      </section>

      {/* How it works */}
      <section className="border-y border-slate-200 bg-white py-16 dark:border-slate-800 dark:bg-slate-950 md:py-24">
        <div className="mx-auto max-w-7xl px-4 sm:px-6">
          <div className="mx-auto max-w-2xl text-center">
            <h2 className="text-3xl font-bold tracking-tight">How it works</h2>
            <p className="mt-3 text-slate-600 dark:text-slate-300">
              From sign-in to your first study session in under a minute.
            </p>
          </div>
          <div className="mx-auto mt-12 grid max-w-5xl gap-6 md:grid-cols-3">
            {steps.map((step, i) => (
              <div key={step.title} className="relative rounded-xl border border-slate-200 p-6 dark:border-slate-800">
                <span className="flex h-9 w-9 items-center justify-center rounded-full bg-indigo-600 text-sm font-semibold text-white">
                  {i + 1}
                </span>
                <h3 className="mt-4 font-semibold">{step.title}</h3>
                <p className="mt-1.5 text-sm text-slate-600 dark:text-slate-300">{step.body}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Trust / principles */}
      <section className="mx-auto max-w-7xl px-4 py-16 sm:px-6 md:py-24">
        <div className="grid items-center gap-10 md:grid-cols-2">
          <div>
            <Badge tone="green" className="mb-4"><ShieldCheck className="h-3.5 w-3.5" /> Honest by design</Badge>
            <h2 className="text-3xl font-bold tracking-tight">Real data. Clear limits.</h2>
            <p className="mt-4 leading-7 text-slate-600 dark:text-slate-300">
              We do not display invented student counts, pass percentages or testimonials. Every
              paper keeps its source URL and checksum, every uncertain extraction is flagged for
              review, and every AI-generated answer says so.
            </p>
            <ul className="mt-6 space-y-3">
              {[
                "Source-linked, checksummed academic documents",
                "Uncertain OCR flagged, never silently rewritten",
                "AI answers labelled as AI-assisted, never as official keys",
                "Predicted papers carry an explicit disclaimer",
              ].map((t) => (
                <li key={t} className="flex items-start gap-2.5 text-sm">
                  <CheckCircle2 className="mt-0.5 h-4 w-4 shrink-0 text-emerald-500" /> {t}
                </li>
              ))}
            </ul>
          </div>
          <Card className="p-6">
            <div className="flex items-center gap-2 text-sm font-medium text-slate-500">
              <Sparkles className="h-4 w-4 text-indigo-500" /> Answer depth adapts to marks
            </div>
            <div className="mt-4 space-y-3">
              {[
                { m: "3 marks", d: "Definition · key points · one-line explanation" },
                { m: "5 marks", d: "Structured explanation · example · equation or diagram" },
                { m: "9 marks", d: "Detailed headings · derivation · worked example" },
                { m: "14 marks", d: "Full exam answer · algorithm · diagram · limitations" },
              ].map((row) => (
                <div key={row.m} className="flex items-start gap-3 rounded-lg border border-slate-100 p-3 dark:border-slate-800">
                  <span className="min-w-[64px] rounded-md bg-indigo-50 px-2 py-0.5 text-center text-xs font-semibold text-indigo-700 dark:bg-indigo-950 dark:text-indigo-300">
                    {row.m}
                  </span>
                  <span className="text-sm text-slate-600 dark:text-slate-300">{row.d}</span>
                </div>
              ))}
            </div>
          </Card>
        </div>
      </section>

      {/* FAQ */}
      <section className="border-t border-slate-200 bg-white py-16 dark:border-slate-800 dark:bg-slate-950 md:py-24">
        <div className="mx-auto max-w-3xl px-4 sm:px-6">
          <h2 className="text-center text-3xl font-bold tracking-tight">Frequently asked questions</h2>
          <div className="mt-10 space-y-3">
            {faqs.map((f) => (
              <details key={f.q} className="group rounded-xl border border-slate-200 bg-white p-5 open:shadow-sm dark:border-slate-800 dark:bg-slate-900">
                <summary className="cursor-pointer list-none font-medium marker:hidden">
                  <span className="flex items-center justify-between gap-4">
                    {f.q}
                    <span className="text-slate-400 transition-transform group-open:rotate-45">+</span>
                  </span>
                </summary>
                <p className="mt-3 text-sm leading-6 text-slate-600 dark:text-slate-300">{f.a}</p>
              </details>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="mx-auto max-w-7xl px-4 py-16 sm:px-6">
        <Card className="relative overflow-hidden bg-indigo-600 p-10 text-center text-white dark:bg-indigo-700">
          <div className="absolute inset-0 -z-0 bg-[radial-gradient(50%_80%_at_50%_0%,rgba(255,255,255,0.15),transparent)]" />
          <div className="relative">
            <h2 className="text-3xl font-bold tracking-tight">Start preparing today</h2>
            <p className="mx-auto mt-3 max-w-xl text-indigo-100">
              Sign in with Google, pick your backlog subjects and get straight to the questions that matter.
            </p>
            <Link href="/login" className="mt-6 inline-block">
              <Button size="lg" className="bg-white text-indigo-700 hover:bg-indigo-50">
                <BookOpen className="h-4 w-4" /> Continue with Google
              </Button>
            </Link>
          </div>
        </Card>
      </section>
    </div>
  );
}
