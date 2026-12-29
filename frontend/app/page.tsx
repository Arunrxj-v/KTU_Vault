import Link from "next/link";
import { BookOpen, CalendarDays, GraduationCap } from "lucide-react";
import { ResourceLinks, SearchForm, StructuredData } from "@/components/academic";
import { BRAND } from "@/lib/brand";
import { pageMetadata, publicFetch, publicOrigin, type ResourceLink } from "@/lib/public";

const description = "Explore KTU previous-year papers, solved questions, syllabus, notes and educational lectures. Plan regular and supplementary exam revision with KTU Mate.";
export const generateMetadata = () => pageMetadata(BRAND.name, description, "/");

type Coverage = { links: ResourceLink[]; subjects: number; papers: number; branches: number; semesters: number };

export default async function Home() {
  const coverage = await publicFetch<Coverage>("/api/public/home").catch(() => null);
  const origin = publicOrigin();
  return <>
    {origin && <StructuredData data={{ "@context": "https://schema.org", "@graph": [
      { "@type": "Organization", name: BRAND.name, url: origin },
      { "@type": "WebSite", name: BRAND.name, url: origin, inLanguage: "en-IN" },
    ] }} />}
    <section className="bg-[#101827] text-white">
      <div className="mx-auto max-w-6xl px-4 py-16 sm:px-8 sm:py-24">
        <div className="max-w-3xl">
          <GraduationCap aria-hidden className="mb-5 size-10 text-blue-300" />
          <h1 className="text-4xl font-bold tracking-tight sm:text-6xl">{BRAND.tagline}</h1>
          <p className="my-6 max-w-2xl text-lg leading-relaxed text-slate-300">
            Find academic resources for APJ Abdul Kalam Technological University. Explore previous-year papers,
            verified solutions, syllabus modules and study resources by scheme and semester.
          </p>
          <SearchForm />
          <div className="mt-6 flex flex-wrap items-center gap-4">
            {coverage?.links.length ? <Link href="/ktu" className="font-semibold text-blue-200 underline">Browse the KTU catalog</Link> : null}
            <Link href="/login" className="rounded-lg border border-slate-600 px-4 py-2 text-sm">Sign in to plan your revision</Link>
          </div>
        </div>
      </div>
    </section>
    <section className="mx-auto max-w-6xl space-y-5 px-4 py-10 sm:px-8">
      <h2 className="text-2xl font-bold">Browse by scheme</h2>
      {coverage?.links.length ? <>
        <p className="text-sm text-ink-secondary">{coverage.subjects} subjects · {coverage.papers} papers · {coverage.branches} branch listings · {coverage.semesters} semesters</p>
        <ResourceLinks links={coverage.links} />
      </> : <p className="text-ink-secondary">{coverage ? "Public resources will appear here after academic and distribution review." : "The academic catalog is temporarily unavailable."}</p>}
      <div className="grid gap-4 pt-4 md:grid-cols-2">
        <div className="space-y-2 rounded-xl border border-line bg-paper p-6">
          <BookOpen className="text-link" aria-hidden />
          <h2 className="text-xl font-semibold">Study by subject</h2>
          <p className="text-ink-secondary">Find published papers, module notes, solved questions and curated lectures where available.</p>
        </div>
        <div className="space-y-2 rounded-xl border border-line bg-paper p-6">
          <CalendarDays className="text-link" aria-hidden />
          <h2 className="text-xl font-semibold">Prepare for your next exam</h2>
          <p className="text-ink-secondary">Use your account to organise regular and supplementary exam preparation, track progress and schedule revision.</p>
        </div>
      </div>
    </section>
  </>;
}
