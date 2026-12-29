import { EVENTS, type AnalyticsEvent } from "@/lib/analytics";
import { publicOrigin } from "@/lib/public";

const headers = { "Cache-Control": "private, no-store", "X-Robots-Tag": "noindex" };

export async function POST(request: Request) {
  const origin = publicOrigin();
  if (process.env.PUBLIC_ANALYTICS !== "true" || !origin || request.headers.get("origin") !== origin) {
    return new Response(null, { status: 404, headers });
  }
  const reader = request.body?.getReader();
  if (!reader) return new Response(null, { status: 400, headers });
  let size = 0;
  const decoder = new TextDecoder();
  let body = "";
  for (;;) {
    const { done, value } = await reader.read();
    if (done) break;
    size += value.byteLength;
    if (size > 256) {
      await reader.cancel();
      return new Response(null, { status: 413, headers });
    }
    body += decoder.decode(value, { stream: true });
  }
  try {
    const { event, channel } = JSON.parse(body + decoder.decode());
    if (EVENTS.includes(event as AnalyticsEvent) && ["direct", "organic", "referral"].includes(channel)) {
      console.info(JSON.stringify({ type: "academic_usage", event, channel }));
      return new Response(null, { status: 204, headers });
    }
  } catch { /* Invalid events are discarded. */ }
  return new Response(null, { status: 400, headers });
}
