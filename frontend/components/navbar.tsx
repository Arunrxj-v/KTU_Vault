"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";
import {
  ChevronDown, GraduationCap, LayoutDashboard, LogOut, Moon, ShieldCheck, Sun,
} from "lucide-react";
import { api } from "@/lib/api";
import { useAuth, useTheme } from "@/components/providers";
import type { Scheme } from "@/lib/types";
import { cn } from "@/components/ui";

export function Navbar() {
  const { user, logout } = useAuth();
  const { theme, toggle } = useTheme();
  const pathname = usePathname();
  const [schemes, setSchemes] = useState<Scheme[]>([]);
  const [menuOpen, setMenuOpen] = useState(false);
  const [liveContext, setLiveContext] = useState<string | null>(null);

  useEffect(() => {
    api<Scheme[]>("/api/catalog/schemes").then(setSchemes).catch(() => {});
  }, []);

  useEffect(() => {
    const handler = (event: Event) => {
      const detail = (event as CustomEvent<{ schemeCode?: string; semester?: number }>).detail;
      if (detail?.schemeCode && detail?.semester) {
        setLiveContext(`${detail.schemeCode} Scheme · S${detail.semester}`);
      }
    };
    window.addEventListener("supplyprep-context", handler);
    return () => window.removeEventListener("supplyprep-context", handler);
  }, []);

  const scheme = schemes.find((s) => s.id === (user?.preferred_scheme_id ?? 2));
  const context = liveContext || [
    scheme ? `${scheme.code} Scheme` : "2019 Scheme",
    user?.preferred_semester ? `S${user.preferred_semester}` : null,
  ].filter(Boolean).join(" · ");

  const links = [
    { href: "/subjects", label: "Subjects" },
    { href: "/papers", label: "Papers" },
    { href: "/saved", label: "Saved" },
  ];

  return (
    <header className="sticky top-0 z-40 border-b border-line bg-white">
      <div className="mx-auto flex h-16 max-w-7xl items-center justify-between gap-4 px-4 sm:px-6">
        {/* Brand */}
        <Link href="/subjects" className="flex shrink-0 items-center gap-2.5">
          <span className="flex h-8 w-8 items-center justify-center rounded-md bg-brand text-white">
            <GraduationCap className="h-4 w-4" />
          </span>
          <span className="text-[15px] font-semibold tracking-tight text-ink">
            KTU SupplyPrep
          </span>
        </Link>

        {/* Segmented navigation */}
        <nav aria-label="Primary" className="hidden items-center rounded-full bg-surface p-0.5 sm:flex">
          {links.map((link) => {
            const active = link.href === "/subjects"
              ? pathname.startsWith("/subjects")
              : pathname.startsWith(link.href);
            return (
              <Link key={link.href} href={link.href}
                className={cn(
                  "rounded-full px-3.5 py-1.5 text-[13px] font-medium transition-colors duration-150",
                  active
                    ? "bg-brand text-white shadow-sm"
                    : "text-ink-secondary hover:text-ink"
                )}>
                {link.label}
              </Link>
            );
          })}
        </nav>

        {/* Context + account */}
        <div className="flex items-center gap-2">
          <Link href="/onboarding"
            className="hidden items-center rounded-full border border-line bg-white px-3 py-1.5 text-[11px] font-medium text-ink-secondary transition-colors hover:border-line-strong hover:text-ink md:flex">
            {context}
          </Link>
          <button onClick={toggle} aria-label="Toggle theme"
            className="hidden h-8 w-8 items-center justify-center rounded-md text-ink-muted transition-colors hover:bg-surface hover:text-ink sm:flex">
            {theme === "dark" ? <Sun className="h-4 w-4" /> : <Moon className="h-4 w-4" />}
          </button>
          {user ? (
            <div className="relative">
              <button onClick={() => setMenuOpen((v) => !v)}
                aria-expanded={menuOpen} aria-haspopup="menu"
                className="flex items-center gap-1.5 rounded-md px-1.5 py-1 text-[13px] text-ink-secondary transition-colors hover:bg-surface hover:text-ink">
                <span className="flex h-7 w-7 items-center justify-center rounded-full bg-brand-info text-[11px] font-semibold text-brand">
                  {user.name.slice(0, 1).toUpperCase()}
                </span>
                <span className="hidden max-w-[110px] truncate lg:block">{user.name}</span>
                <ChevronDown className="h-3.5 w-3.5" />
              </button>
              {menuOpen && (
                <div role="menu"
                  className="absolute right-0 mt-2 w-52 overflow-hidden rounded-card border border-line bg-white py-1 shadow-lg">
                  <p className="truncate px-3 py-1.5 text-[11px] text-ink-muted">{user.email}</p>
                  <Link href="/dashboard" onClick={() => setMenuOpen(false)}
                    className="flex items-center gap-2 px-3 py-2 text-[13px] text-ink-body hover:bg-surface">
                    <LayoutDashboard className="h-3.5 w-3.5" /> Dashboard
                  </Link>
                  {user.role === "admin" && (
                    <Link href="/admin" onClick={() => setMenuOpen(false)}
                      className="flex items-center gap-2 px-3 py-2 text-[13px] text-ink-body hover:bg-surface">
                      <ShieldCheck className="h-3.5 w-3.5" /> Administration
                    </Link>
                  )}
                  <button onClick={() => void logout()}
                    className="flex w-full items-center gap-2 px-3 py-2 text-left text-[13px] text-bad-text hover:bg-bad-bg">
                    <LogOut className="h-3.5 w-3.5" /> Sign out
                  </button>
                </div>
              )}
            </div>
          ) : (
            <Link href="/login">
              <span className="inline-flex h-8 items-center rounded-md bg-brand px-3 text-xs font-medium text-white transition-colors hover:bg-brand-hover">
                Sign in
              </span>
            </Link>
          )}
        </div>
      </div>
    </header>
  );
}
