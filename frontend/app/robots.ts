import type { MetadataRoute } from "next";
import { indexEnabled, publicOrigin } from "@/lib/public";

export const dynamic = "force-dynamic";
export default function robots(): MetadataRoute.Robots {
  if (!indexEnabled()) return { rules: { userAgent: "*", disallow: "/" } };
  return { rules: { userAgent: "*", allow: "/" }, sitemap: `${publicOrigin()}/sitemap.xml` };
}
