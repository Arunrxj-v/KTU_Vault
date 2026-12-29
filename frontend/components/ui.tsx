"use client";

import { ButtonHTMLAttributes, HTMLAttributes, ReactNode } from "react";
import { Loader2 } from "lucide-react";

export function cn(...classes: (string | false | null | undefined)[]) {
  return classes.filter(Boolean).join(" ");
}

type ButtonVariant = "primary" | "secondary" | "ghost" | "outline" | "danger" | "success";
type ButtonSize = "sm" | "md" | "lg";

const variants: Record<ButtonVariant, string> = {
  primary: "bg-brand text-white hover:bg-brand-hover active:bg-brand-active disabled:bg-brand/40",
  secondary: "bg-brand-info text-brand hover:bg-brand-selected dark:bg-brand-selected dark:text-link dark:hover:bg-[#2A4D85]",
  ghost: "text-ink-secondary hover:bg-surface hover:text-ink",
  outline: "border border-line-strong bg-paper text-ink-body hover:bg-surface",
  danger: "bg-bad text-white hover:opacity-90",
  success: "bg-okay text-white hover:opacity-90",
};

const sizes: Record<ButtonSize, string> = {
  sm: "h-9 px-3 text-xs gap-1.5 sm:h-8",
  md: "h-10 px-4 text-[13px] gap-2 sm:h-9",
  lg: "h-11 px-5 text-sm gap-2",
};

export function Button({
  variant = "primary", size = "md", loading, className, children, ...props
}: ButtonHTMLAttributes<HTMLButtonElement> & {
  variant?: ButtonVariant; size?: ButtonSize; loading?: boolean;
}) {
  return (
    <button
      className={cn(
        "inline-flex items-center justify-center rounded-md font-medium transition-colors duration-150 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-60",
        variants[variant], sizes[size], className
      )}
      disabled={loading || props.disabled}
      {...props}
    >
      {loading && <Loader2 className="h-4 w-4 animate-spin" />}
      {children}
    </button>
  );
}

export function Card({ className, children, ...props }: HTMLAttributes<HTMLDivElement>) {
  return (
    <div className={cn("rounded-card border border-line bg-paper shadow-card", className)} {...props}>
      {children}
    </div>
  );
}

const badgeTones = {
  neutral: "bg-surface text-ink-secondary",
  indigo: "bg-brand-info text-brand dark:bg-brand-selected dark:text-link",
  green: "bg-okay-bg text-okay-text",
  amber: "bg-warn-bg text-warn-text",
  rose: "bg-bad-bg text-bad-text",
};

export function Badge({ children, tone = "neutral", className, title }: {
  children: ReactNode; tone?: keyof typeof badgeTones; className?: string; title?: string;
}) {
  return (
    <span title={title} className={cn(
      "inline-flex items-center gap-1 rounded px-1.5 py-0.5 text-[12px] font-medium",
      badgeTones[tone], className)}>
      {children}
    </span>
  );
}

export function ProgressBar({ value, className, tone = "indigo" }: {
  value: number; className?: string; tone?: "indigo" | "green";
}) {
  const clamped = Math.max(0, Math.min(100, value || 0));
  return (
    <div className={cn("h-1.5 w-full overflow-hidden rounded-full bg-surface", className)}>
      <div className={cn("h-full rounded-full transition-all duration-300",
        tone === "green" ? "bg-okay-text" : "bg-brand")}
        style={{ width: `${clamped}%` }} />
    </div>
  );
}

export function ProgressRing({ value, size = 72, stroke = 7, label }: {
  value: number; size?: number; stroke?: number; label?: string;
}) {
  const clamped = Math.max(0, Math.min(100, value || 0));
  const radius = (size - stroke) / 2;
  const circumference = 2 * Math.PI * radius;
  const offset = circumference - (clamped / 100) * circumference;
  return (
    <div className="relative inline-flex items-center justify-center" style={{ width: size, height: size }}>
      <svg width={size} height={size} className="-rotate-90">
        <circle cx={size / 2} cy={size / 2} r={radius} fill="none" strokeWidth={stroke} className="stroke-surface" />
        <circle cx={size / 2} cy={size / 2} r={radius} fill="none" strokeWidth={stroke}
          strokeLinecap="round" strokeDasharray={circumference} strokeDashoffset={offset}
          className="stroke-brand transition-all duration-500" />
      </svg>
      <div className="absolute inset-0 flex flex-col items-center justify-center">
        <span className="text-sm font-semibold text-ink">{Math.round(clamped)}%</span>
        {label && <span className="text-[11px] text-ink-muted">{label}</span>}
      </div>
    </div>
  );
}

export function Spinner({ className }: { className?: string }) {
  return <Loader2 className={cn("h-5 w-5 animate-spin text-brand", className)} />;
}

export function LoadingBlock({ label = "Loading…" }: { label?: string }) {
  return (
    <div className="flex items-center justify-center gap-3 rounded-card border border-dashed border-line py-14 text-sm text-ink-muted">
      <Spinner /> {label}
    </div>
  );
}

export function EmptyState({ icon, title, description, action }: {
  icon?: ReactNode; title: string; description?: string; action?: ReactNode;
}) {
  return (
    <div className="flex flex-col items-center justify-center rounded-card border border-dashed border-line bg-paper px-6 py-12 text-center">
      {icon && <div className="mb-3 text-ink-muted">{icon}</div>}
      <h3 className="text-sm font-semibold text-ink">{title}</h3>
      {description && <p className="mt-1 max-w-md text-sm text-ink-secondary">{description}</p>}
      {action && <div className="mt-4">{action}</div>}
    </div>
  );
}

export function Stat({ label, value, hint, icon }: {
  label: string; value: ReactNode; hint?: string; icon?: ReactNode;
}) {
  return (
    <Card className="min-w-0 p-4">
      <div className="flex min-w-0 items-center justify-between gap-2">
        <p className="min-w-0 break-words text-[12px] font-medium uppercase tracking-wide text-ink-muted">{label}</p>
        {icon && <span className="shrink-0 text-brand">{icon}</span>}
      </div>
      <p className="mt-1.5 break-words text-xl font-semibold text-ink">{value}</p>
      {hint && <p className="mt-0.5 break-words text-[12px] text-ink-muted">{hint}</p>}
    </Card>
  );
}

export function SectionTitle({ title, subtitle, action }: {
  title: string; subtitle?: string; action?: ReactNode;
}) {
  return (
    <div className="mb-4 flex flex-wrap items-end justify-between gap-2">
      <div>
        <h2 className="text-lg font-semibold tracking-heading text-ink">{title}</h2>
        {subtitle && <p className="mt-0.5 text-[13px] text-ink-secondary">{subtitle}</p>}
      </div>
      {action}
    </div>
  );
}
