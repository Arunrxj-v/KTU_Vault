import Link from "next/link";
import { ResourceLinks, SearchForm } from "@/components/academic";
import { pageMetadata, publicFetch, type ResourceLink } from "@/lib/public";

export const generateMetadata = () => pageMetadata("Academic resource search", "Search approved KTU academic resources.", "/search", false);

export default async function Search({ searchParams }: { searchParams: Promise<{ q?: string; page?: string }> }) {
  const params = await searchParams;
  const q = typeof params.q === "string" ? params.q.trim().slice(0, 120) : "";
  const current = Math.max(1, Math.min(417, Number(params.page) || 1));
  const offset = (Math.floor(current) - 1) * 24;
  const results = await publicFetch<{ items: ResourceLink[]; total: number }>(
    `/api/public/search?${new URLSearchParams({ q, offset: String(offset) })}`);
  const href = (page: number) => `/search?${new URLSearchParams({ q, page: String(page) })}`;
  return <div className="mx-auto max-w-5xl space-y-5 px-4 py-10">
    <h1 className="text-3xl font-bold">Find academic resources</h1>
    <SearchForm query={q} />
    <p>{results?.total ?? 0} matching subjects</p>
    <ResourceLinks links={results?.items ?? []} />
    <nav aria-label="Search pages" className="flex gap-5 text-link">
      {current > 1 && <Link href={href(current - 1)}>Previous</Link>}
      {results && offset + 24 < results.total && current < 417 && <Link href={href(current + 1)}>Next</Link>}
    </nav>
  </div>;
}
