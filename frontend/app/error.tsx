"use client";

import Link from "next/link";

export default function ErrorPage({ reset }: { reset: () => void }) {
  return <div className="mx-auto max-w-2xl space-y-4 px-4 py-16">
    <h1 className="text-3xl font-bold">Temporarily unavailable</h1>
    <p>The academic catalog could not load.</p>
    <button className="mr-5 rounded bg-brand px-4 py-2 text-white" onClick={reset}>Try again</button>
    <Link className="text-link underline" href="/">Return home</Link>
  </div>;
}
