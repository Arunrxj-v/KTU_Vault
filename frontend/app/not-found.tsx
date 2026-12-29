import Link from "next/link";
import { BRAND } from "@/lib/brand";

export default function NotFound() {
  return <div className="mx-auto max-w-2xl space-y-4 px-4 py-16">
    <h1 className="text-3xl font-bold">Resource unavailable</h1>
    <p>This page may have moved or be awaiting publication review.</p>
    <Link className="text-link underline" href="/">{BRAND.name} home</Link>
  </div>;
}
