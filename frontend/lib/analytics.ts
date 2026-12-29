export const EVENTS = [
  "subject_viewed", "paper_viewed", "answer_expanded", "notes_accessed", "video_clicked",
  "registration_initiated", "registration_completed", "bookmark_created", "revision_plan_created",
] as const;

export type AnalyticsEvent = typeof EVENTS[number];

export function track(event: AnalyticsEvent) {
  if (typeof window === "undefined" || navigator.doNotTrack === "1") return;
  try {
    if (localStorage.getItem("ktu-mate-analytics") !== "allow") return;
    let channel = "direct";
    if (document.referrer) {
      const hostname = new URL(document.referrer).hostname;
      if (/^(www\.)?(google\.[a-z.]+|bing\.com|duckduckgo\.com)$/.test(hostname)) channel = "organic";
      else if (hostname !== window.location.hostname) channel = "referral";
      else channel = sessionStorage.getItem("ktu-mate-channel") ?? channel;
    }
    sessionStorage.setItem("ktu-mate-channel", channel);
    void fetch("/api/analytics", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ event, channel }), keepalive: true, credentials: "omit",
    }).catch(() => {});
  } catch { /* Storage may be disabled. */ }
}
