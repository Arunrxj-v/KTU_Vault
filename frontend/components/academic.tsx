import Link from "next/link";
import { Search } from "lucide-react";
import { PublicAnalytics } from "./public-analytics";
import ReactMarkdown from "react-markdown";
import rehypeKatex from "rehype-katex";
import remarkGfm from "remark-gfm";
import remarkMath from "remark-math";
import { normalizeMath } from "@/lib/markdown";
import { publicOrigin, type AcademicPage, type ResourceLink, type VideoLink } from "@/lib/public";

export function StructuredData({ data }: { data: object }) {
  return <script type="application/ld+json"
    dangerouslySetInnerHTML={{ __html: JSON.stringify(data).replace(/</g, "\\u003c") }} />;
}

export function ResourceLinks({ links }: { links: ResourceLink[] }) {
  if (!links.length) return null;
  return <ul className="grid gap-2 sm:grid-cols-2">
    {links.map((entry) => <li key={entry.path}>
      <Link className="block rounded-lg border border-line bg-paper px-4 py-3 text-link hover:border-brand"
        href={entry.path} prefetch={false}>{entry.title}</Link>
    </li>)}
  </ul>;
}

function VideoLinks({ videos }: { videos: VideoLink[] }) {
  if (!videos.length) return null;
  return <ul aria-label="Verified educational videos" className="space-y-2 text-sm">
    {videos.map((video, i) => <li key={`${video.url}-${i}`}>
      <a className="text-link underline" href={video.url} data-academic-event="video_clicked" rel="noreferrer">{video.title} · YouTube</a>
    </li>)}
  </ul>;
}

export function SearchForm({ query = "" }: { query?: string }) {
  return <form action="/search" className="flex flex-col gap-2.5 sm:flex-row">
    <label htmlFor="resource-search" className="sr-only">Find academic resources</label>
    <div className="relative min-w-0 flex-1">
      <Search aria-hidden className="pointer-events-none absolute left-3.5 top-1/2 size-4 -translate-y-1/2 text-ink-muted" />
      <input id="resource-search" name="q" defaultValue={query} maxLength={120}
        className="h-12 w-full rounded-xl border border-line bg-paper pl-10 pr-4 text-[15px] text-ink placeholder:text-ink-muted focus:border-brand focus:outline-none focus:ring-2 focus:ring-brand/20"
        placeholder="Subject code, semester, exam date or topic" />
    </div>
    <button className="h-12 rounded-xl bg-blue-600 px-6 font-semibold text-white transition-colors hover:bg-blue-700 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-400 focus-visible:ring-offset-2" type="submit">Search</button>
  </form>;
}

export function AcademicContent({ page, marks }: { page: AcademicPage; marks?: number }) {
  const origin = publicOrigin();
  const blocks = page.blocks?.filter((block) => !marks || block.marks === marks) ?? [];
  return <article className="mx-auto max-w-5xl space-y-6 px-4 py-8 sm:px-6">
    {process.env.PUBLIC_ANALYTICS === "true" && <PublicAnalytics event={page.path.includes("/papers/") ? "paper_viewed" : page.path.split("/").length === 4 && /-\d+$/.test(page.path) ? "subject_viewed" : undefined} />}
    <nav aria-label="Breadcrumb"><ol className="flex flex-wrap gap-2 text-sm text-ink-secondary">
      <li><Link href="/">Home</Link></li>
      {page.breadcrumbs.map((item, i) => <li key={item.path}>
        <span aria-hidden> / </span>
        {i === page.breadcrumbs.length - 1 ? <span aria-current="page">{item.title}</span> :
          <Link className="text-link" href={item.path}>{item.title}</Link>}
      </li>)}
    </ol></nav>
    {origin && page.breadcrumbs.length >= 2 && <StructuredData data={{
      "@context": "https://schema.org", "@type": "BreadcrumbList",
      itemListElement: page.breadcrumbs.map((item, i) => ({
        "@type": "ListItem", position: i + 1, name: item.title, item: new URL(item.path, origin).href,
      })),
    }} />}
    <header className="space-y-3 border-b border-line pb-6">
      <h1 className="break-words text-3xl font-bold tracking-tight sm:text-4xl">{page.title}</h1>
      <p className="text-ink-secondary">{page.description}</p>
      {page.facts && <ul className="flex flex-wrap gap-2">{page.facts.map((fact) =>
        <li className="rounded-md bg-surface px-2 py-1 text-sm" key={fact}>{fact}</li>)}</ul>}
      {page.source && <p className="text-sm">Source: {page.source}
        {page.source_url && <> · <a className="text-link underline" href={page.source_url} data-academic-event={page.path.includes("/notes/") ? "notes_accessed" : undefined} rel="noreferrer">Open original source</a></>}
      </p>}
      {origin && <a className="inline-block text-sm text-link underline" rel="noreferrer"
        href={`https://wa.me/?text=${encodeURIComponent(new URL(page.path, origin).href)}`}>Share on WhatsApp</a>}
    </header>
    <ResourceLinks links={page.links ?? []} />
    <VideoLinks videos={page.videos ?? []} />
    {page.blocks?.some((block) => block.marks) && page.path.includes("/papers/") &&
      <form className="flex flex-wrap items-center gap-2">
        <label htmlFor="marks">Marks</label>
        <select id="marks" name="marks" defaultValue={marks || ""} className="rounded border border-line bg-paper p-2">
          <option value="">All questions</option>
          {[...new Set(page.blocks.flatMap((block) => block.marks ? [block.marks] : []))].sort((a, b) => a - b)
            .map((value) => <option key={value}>{value}</option>)}
        </select>
        <button className="rounded bg-brand px-4 py-2 text-white">Filter</button>
      </form>}
    {!blocks.length && marks && <p>No questions match this mark value.</p>}
    {blocks.map((block, i) => <section key={i} className="space-y-3 rounded-xl border border-line bg-paper p-4 sm:p-6">
      <h2 className="text-lg font-semibold">{block.title}{block.marks ? ` · ${block.marks} marks` : ""}</h2>
      {block.text && <div className="academic-markdown overflow-x-auto whitespace-pre-wrap">
        <ReactMarkdown skipHtml disallowedElements={["img", "a"]} unwrapDisallowed
          remarkPlugins={[remarkMath]} rehypePlugins={[rehypeKatex]}>{normalizeMath(block.text)}</ReactMarkdown>
      </div>}
      {block.markdown && <details open className="space-y-3">
        <summary data-academic-event="answer_expanded" className="cursor-pointer text-link">Verified answer</summary>
        <div className="academic-markdown overflow-x-auto">
          <ReactMarkdown skipHtml disallowedElements={["img", "a"]} unwrapDisallowed
            remarkPlugins={[remarkGfm, remarkMath]} rehypePlugins={[rehypeKatex]}>{normalizeMath(block.markdown)}</ReactMarkdown>
        </div>
      </details>}
      <ResourceLinks links={block.links ?? []} />
      <VideoLinks videos={block.videos ?? []} />
    </section>)}
  </article>;
}
