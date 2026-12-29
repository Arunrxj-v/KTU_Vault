import { indexEnabled, publicOrigin } from "@/lib/public";
import { sitemapCatalog, xmlResponse } from "@/lib/sitemap";

export const dynamic = "force-dynamic";

export async function GET(request: Request) {
  const origin = publicOrigin();
  if (!origin || !indexEnabled()) return new Response(null, { status: 404 });
  const data = await sitemapCatalog();
  return xmlResponse("sitemapindex", [
    "/sitemaps/directories.xml",
    ...(data?.subjects ?? []).map((id) => `/sitemaps/subject-${id}.xml`),
  ], origin, request);
}
