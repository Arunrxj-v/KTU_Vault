import type { Metadata } from "next";
import { cache } from "react";
import { BRAND } from "./brand";

export type ResourceLink = { title: string; path: string; description?: string };
export type VideoLink = { title: string; url: string };
export type Block = { title: string; text?: string; markdown?: string; marks?: number; links?: ResourceLink[]; videos?: VideoLink[] };
export type AcademicPage = ResourceLink & {
  breadcrumbs: ResourceLink[];
  blocks?: Block[];
  links?: ResourceLink[];
  facts?: string[];
  videos?: VideoLink[];
  source?: string;
  source_url?: string;
};

export function publicOrigin() {
  const configured = process.env.PUBLIC_BASE_URL;
  if (!configured) return undefined;
  try {
    const url = new URL(configured);
    if (url.protocol === "https:" && !url.username && !url.password &&
        url.pathname === "/" && !url.search && !url.hash) return url.origin;
  } catch { /* Leave indexation disabled for invalid configuration. */ }
}

export const indexEnabled = () => !!publicOrigin() && process.env.PUBLIC_INDEXING === "true";

export async function publicFetch<T>(path: string): Promise<T | null> {
  const base = process.env.INTERNAL_API_URL || "http://127.0.0.1:8000";
  const result = await fetch(new URL(path, base), {
    cache: "no-store", signal: AbortSignal.timeout(6000), redirect: "error",
  });
  if (result.status === 404) return null;
  if (!result.ok) throw new Error("Academic catalog is temporarily unavailable");
  return result.json() as Promise<T>;
}

export const academicPage = cache((path: string) =>
  publicFetch<AcademicPage>(`/api/public/page?${new URLSearchParams({ path })}`));

export function pageMetadata(title: string, description: string, path: string, index = true): Metadata {
  const origin = publicOrigin();
  const canonical = origin ? new URL(path, origin) : undefined;
  return {
    title: { absolute: path === "/" ? `${BRAND.name} · KTU Exam Resources` : `${title} | ${BRAND.name}` },
    description,
    alternates: canonical ? { canonical } : undefined,
    robots: { index: index && indexEnabled(), follow: true },
    openGraph: { title, description, url: canonical, siteName: BRAND.name,
      locale: "en_IN", type: "website", images: origin ? [`${origin}/opengraph-image`] : undefined },
    twitter: { card: "summary_large_image", title, description,
      images: origin ? [`${origin}/opengraph-image`] : undefined },
  };
}
