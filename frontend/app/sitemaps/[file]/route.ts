import { indexEnabled, publicOrigin } from "@/lib/public";
import { sitemapCatalog, xmlResponse } from "@/lib/sitemap";

export const dynamic = "force-dynamic";

export async function GET(request: Request, context: { params: Promise<{ file: string }> }) {
  const origin = publicOrigin();
  const { file } = await context.params;
  const subject = /^subject-(\d{1,9})\.xml$/.exec(file);
  if (!origin || !indexEnabled() || (file !== "directories.xml" && !subject)) {
    return new Response(null, { status: 404 });
  }
  const data = await sitemapCatalog(subject ? Number(subject[1]) : undefined);
  if (!data || (subject && !data.paths.length)) return new Response(null, { status: 404 });
  return xmlResponse("urlset", subject ? data.paths : ["/", ...data.paths], origin, request);
}
