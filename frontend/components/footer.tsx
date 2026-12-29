"use client";

import { BRAND } from "@/lib/brand";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { GraduationCap } from "lucide-react";

const WORKSPACE_ROUTES = ["/subjects", "/papers", "/saved"];

export function Footer() {
  const pathname = usePathname();
  const compact = WORKSPACE_ROUTES.some((route) => pathname.startsWith(route));

  if (compact) {
    return (
      <footer className="mt-10 border-t border-line bg-paper">
        <div className="mx-auto flex max-w-7xl flex-wrap items-center justify-center gap-x-2 gap-y-1 px-4 py-3 text-[12px] text-ink-muted sm:px-6">
          <span className="font-medium text-ink-secondary">{BRAND.name}</span>
          <span aria-hidden>·</span>
          <Link href="/privacy" className="hover:text-brand">Privacy Policy</Link>
          <span aria-hidden>·</span>
          <Link href="/terms" className="hover:text-brand">Terms of Use</Link>
          <span className="hidden sm:inline" aria-hidden>·</span>
          <span className="hidden sm:inline">Not affiliated with KTU</span>
        </div>
      </footer>
    );
  }

  return (
    <footer className="mt-16 border-t border-line bg-paper">
      <div className="mx-auto grid max-w-7xl gap-8 px-4 py-10 sm:px-6 md:grid-cols-4">
        <div className="md:col-span-2">
          <div className="flex items-center gap-2">
            <span className="flex h-7 w-7 items-center justify-center rounded-md bg-brand text-white">
              <GraduationCap className="h-4 w-4" />
            </span>
            <span className="text-[14px] font-semibold text-ink">{BRAND.name}</span>
          </div>
          <p className="mt-3 max-w-md text-[13px] leading-6 text-ink-secondary">
            Supplementary examination preparation for APJ Abdul Kalam Technological University
            students: real previous papers, syllabus-linked answers and evidence-based practice.
          </p>
          <p className="mt-3 text-[12px] text-ink-muted">
            Not affiliated with or endorsed by KTU. Question papers remain the property of the
            university.
          </p>
        </div>
        <div>
          <h4 className="text-[12px] font-semibold uppercase tracking-wide text-ink-muted">Platform</h4>
          <ul className="mt-3 space-y-2 text-[13px] text-ink-secondary">
            <li><Link href="/dashboard" className="hover:text-brand">Dashboard</Link></li>
            <li><Link href="/search" className="hover:text-brand">Academic resources</Link></li>
            <li><Link href="/about" className="hover:text-brand">About and contact</Link></li>
            <li><Link href="/profile" className="hover:text-brand">Profile</Link></li>
          </ul>
        </div>
        <div>
          <h4 className="text-[12px] font-semibold uppercase tracking-wide text-ink-muted">Legal</h4>
          <ul className="mt-3 space-y-2 text-[13px] text-ink-secondary">
            <li><Link href="/privacy" className="hover:text-brand">Privacy Policy</Link></li>
            <li><Link href="/terms" className="hover:text-brand">Terms of Use</Link></li>
          </ul>
        </div>
      </div>
      <div className="border-t border-line-subtle py-4 text-center text-[12px] text-ink-muted">
        © {new Date().getFullYear()} {BRAND.name} · Academic data sourced from public KTU materials
      </div>
    </footer>
  );
}
