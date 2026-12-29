"use client";

import { BRAND } from "@/lib/brand";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";
import {
  BookOpen, ChevronDown, GraduationCap, LayoutDashboard, LogOut, Moon, ShieldCheck,
  Sun, UserRound,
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
  const [scope, setScope] = useState<"regular" | "backlog">("regular");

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

  useEffect(() => {
    const read = () => {
      const fromUrl = new URLSearchParams(window.location.search).get("scope");
      const saved = localStorage.getItem("supplyprep-dashboard-scope");
      const value = fromUrl === "regular" || fromUrl === "backlog" ? fromUrl : saved;
      if (value === "regular" || value === "backlog") setScope(value);
    };
    read();
    const handler = (event: Event) => {
      const detail = (event as CustomEvent<"regular" | "backlog">).detail;
      if (detail === "regular" || detail === "backlog") setScope(detail);
    };
    window.addEventListener("supplyprep-scope", handler);
    window.addEventListener("popstate", read);
    return () => {
      window.removeEventListener("supplyprep-scope", handler);
      window.removeEventListener("popstate", read);
    };
  }, []);

  const scheme = schemes.find((s) => s.id === (user?.preferred_scheme_id ?? 2));
  const context = liveContext || [
    scheme ? `${scheme.code} Scheme` : "2019 Scheme",
    user?.preferred_semester ? `S${user.preferred_semester}` : null,
  ].filter(Boolean).join(" · ");

  const links = user ? [
    { href: "/dashboard?scope=regular", label: "Regular", icon: LayoutDashboard, scope: "regular" as const },
    { href: "/dashboard?scope=backlog", label: "Supply", icon: LayoutDashboard, scope: "backlog" as const },
    { href: "/subjects", label: "Subjects", icon: BookOpen },
    { href: "/profile", label: "Profile", icon: UserRound },
  ] : [{ href: "/search", label: "Academic resources", icon: BookOpen, scope: undefined }];

  return (
    <header className="sticky top-0 z-40 border-b border-line bg-paper">
      <div className="mx-auto max-w-7xl px-3 sm:px-6">
        <div className="flex h-14 items-center justify-between gap-3 sm:h-16">
          {/* Brand */}
          <Link href={user ? "/dashboard" : "/"} className="flex shrink-0 items-center gap-2.5">
            <span className="flex h-8 w-8 items-center justify-center rounded-md bg-brand text-white">
              <GraduationCap className="h-4 w-4" />
            </span>
            <span className="text-[15px] font-semibold tracking-tight text-ink">
              {BRAND.name}
            </span>
          </Link>

          {/* Segmented navigation (tablet/desktop) */}
          <nav aria-label="Primary" className="hidden items-center rounded-full bg-surface p-0.5 sm:flex">
            {links.map((link) => {
              const active = link.scope
                ? pathname === "/dashboard" && scope === link.scope
                : pathname.startsWith(link.href);
              return (
                <Link key={link.href} href={link.href} aria-current={active ? "page" : undefined}
                  onClick={() => link.scope && window.dispatchEvent(
                    new CustomEvent("supplyprep-scope", { detail: link.scope })
                  )}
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
            <span
              title="Current academic context"
              className="hidden items-center rounded-full border border-line bg-paper px-3 py-1.5 text-[12px] font-medium text-ink-secondary md:flex">
              {context}
            </span>
            <button onClick={toggle} aria-label="Toggle theme"
              className="flex h-9 w-9 items-center justify-center rounded-md text-ink-muted transition-colors hover:bg-surface hover:text-ink sm:h-8 sm:w-8">
              {theme === "dark" ? <Sun className="h-4 w-4" /> : <Moon className="h-4 w-4" />}
            </button>
            {user ? (
              <div className="relative">
                <button onClick={() => setMenuOpen((v) => !v)}
                  aria-expanded={menuOpen} aria-haspopup="menu"
                  className="flex items-center gap-1.5 rounded-md px-1.5 py-1 text-[13px] text-ink-secondary transition-colors hover:bg-surface hover:text-ink">
                  <span className="flex h-8 w-8 items-center justify-center rounded-full bg-brand-info text-[12px] font-semibold text-brand dark:bg-brand-selected dark:text-link sm:h-7 sm:w-7">
                    {user.name.slice(0, 1).toUpperCase()}
                  </span>
                  <span className="hidden max-w-[110px] truncate lg:block">{user.name}</span>
                  <ChevronDown className="hidden h-3.5 w-3.5 sm:block" />
                </button>
                {menuOpen && (
                  <div role="menu"
                    className="absolute right-0 mt-2 w-52 overflow-hidden rounded-card border border-line bg-paper py-1 shadow-lg">
                    <p className="truncate px-3 py-1.5 text-[12px] text-ink-muted">{user.email}</p>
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

        {/* Compact primary navigation on phones */}
        <nav aria-label="Primary mobile" className="flex w-full min-w-0 items-center gap-1 border-t border-line-subtle py-1.5 sm:hidden">
          {links.map((link) => {
            const active = link.scope
              ? pathname === "/dashboard" && scope === link.scope
              : pathname.startsWith(link.href);
            const Icon = link.icon;
            return (
              <Link key={link.href} href={link.href} aria-current={active ? "page" : undefined}
                onClick={() => link.scope && window.dispatchEvent(
                  new CustomEvent("supplyprep-scope", { detail: link.scope })
                )}
                className={cn(
                  "flex min-h-[44px] min-w-0 flex-1 items-center justify-center gap-1 rounded-md px-1.5 text-[11px] font-medium transition-colors",
                  active
                    ? "bg-brand text-white"
                    : "text-ink-secondary hover:bg-surface hover:text-ink"
                )}>
                <Icon className="h-3.5 w-3.5 shrink-0" /> <span className="truncate">{link.label}</span>
              </Link>
            );
          })}
        </nav>
      </div>
    </header>
  );
}
