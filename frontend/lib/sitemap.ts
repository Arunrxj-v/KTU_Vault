import { publicFetch } from "./public";

export type SitemapCatalog = { paths: string[]; subjects?: number[] };
export const sitemapCatalog = (subject?: number) => publicFetch<SitemapCatalog>(
  subject ? `/api/public/sitemap?subject_id=${subject}` : "/api/public/sitemap",
);

function xmlEscape(value: string) {
  return value.replace(/[<>&"']/g, (char) => ({
    "<": "&lt;", ">": "&gt;", "&": "&amp;", '"': "&quot;", "'": "&apos;",
  })[char]!);
}

export function xmlResponse(kind: "sitemapindex" | "urlset", paths: string[], origin: string, request: Request) {
  const tag = kind === "sitemapindex" ? "sitemap" : "url";
  const body = `<?xml version="1.0" encoding="UTF-8"?>\n<${kind} xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${paths.map(
    (path) => `<${tag}><loc>${xmlEscape(new URL(path, origin).href)}</loc></${tag}>`,
  ).join("")}</${kind}>`;
  if (paths.length > 50_000 || Buffer.byteLength(body) > 50_000_000) return new Response(null, { status: 503 });
  const headers = { "Content-Type": "application/xml; charset=utf-8", "Cache-Control": "public, max-age=60" };
  const hash = awaitHash(body);
  return hash.then((etag) => new Response(request.headers.get("if-none-match") === etag ? null : body, {
    status: request.headers.get("if-none-match") === etag ? 304 : 200,
    headers: { ...headers, ETag: etag },
  }));
}

async function awaitHash(body: string) {
  const hash = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(body));
  return `"${Buffer.from(hash).toString("hex")}"`;
}
