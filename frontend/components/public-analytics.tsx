"use client";

import { useEffect, useState } from "react";
import { track, type AnalyticsEvent } from "@/lib/analytics";

export function PublicAnalytics({ event }: { event?: AnalyticsEvent }) {
  useEffect(() => {
    if (event) track(event);
    function click(e: MouseEvent) {
      if (!(e.target instanceof Element)) return;
      const action = e.target.closest<HTMLElement>("[data-academic-event]")?.dataset.academicEvent;
      if (action === "answer_expanded" || action === "video_clicked" || action === "notes_accessed") track(action);
    }
    document.addEventListener("click", click);
    return () => document.removeEventListener("click", click);
  }, [event]);
  return null;
}

export function AnalyticsPreference() {
  const [allowed, setAllowed] = useState(false);
  useEffect(() => {
    setAllowed(localStorage.getItem("ktu-mate-analytics") === "allow");
  }, []);
  return <button type="button" aria-pressed={allowed} className="text-link underline" onClick={() => {
    localStorage.setItem("ktu-mate-analytics", allowed ? "deny" : "allow");
    setAllowed(!allowed);
  }}>{allowed ? "Disable optional usage analytics" : "Allow optional usage analytics"}</button>;
}
