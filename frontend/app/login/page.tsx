"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { AlertCircle, GraduationCap, Mail, ShieldCheck } from "lucide-react";
import { API_URL, api } from "@/lib/api";
import { useAuth } from "@/components/providers";
import { Badge, Button, Card, Spinner } from "@/components/ui";

interface Providers {
  google: boolean;
  dev: boolean;
}

function GoogleIcon() {
  return (
    <svg viewBox="0 0 24 24" className="h-4 w-4" aria-hidden>
      <path fill="#4285F4" d="M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.5h6.5a5.6 5.6 0 0 1-2.4 3.6v3h3.9c2.2-2.1 3.5-5.2 3.5-8.8Z" />
      <path fill="#34A853" d="M12 24c3.2 0 6-1.1 8-2.9l-3.9-3a7.2 7.2 0 0 1-10.7-3.8h-4v3.1A12 12 0 0 0 12 24Z" />
      <path fill="#FBBC05" d="M5.4 14.3a7.2 7.2 0 0 1 0-4.6V6.6h-4a12 12 0 0 0 0 10.8l4-3.1Z" />
      <path fill="#EA4335" d="M12 4.8c1.8 0 3.4.6 4.6 1.8l3.4-3.4A12 12 0 0 0 1.4 6.6l4 3.1A7.2 7.2 0 0 1 12 4.8Z" />
    </svg>
  );
}

export default function LoginPage() {
  const router = useRouter();
  const { refresh } = useAuth();
  const [providers, setProviders] = useState<Providers | null>(null);
  const [email, setEmail] = useState("");
  const [name, setName] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    api<Providers>("/api/auth/providers").then(setProviders).catch(() => setProviders({ google: false, dev: false }));
  }, []);

  const googleSignIn = () => {
    if (!providers?.google) {
      setError(
        "Google OAuth is not configured on this server yet. Set GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET in .env (see README) to enable it."
      );
      return;
    }
    window.location.href = `${API_URL}/api/auth/google`;
  };

  const devSignIn = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      await api("/api/auth/dev-login", { method: "POST", json: { email, name } });
      await refresh();
      router.push("/onboarding");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Sign-in failed");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="mx-auto flex max-w-5xl flex-col items-center gap-10 px-4 py-16 sm:px-6 md:flex-row md:items-stretch md:py-24">
      <div className="flex flex-1 flex-col justify-center">
        <span className="flex h-12 w-12 items-center justify-center rounded-2xl bg-indigo-600 text-white">
          <GraduationCap className="h-6 w-6" />
        </span>
        <h1 className="mt-5 text-3xl font-bold tracking-tight sm:text-4xl">Welcome back</h1>
        <p className="mt-3 max-w-md text-slate-600 dark:text-slate-300">
          Sign in to sync your backlog subjects, completed questions, bookmarks and revision
          schedule across all your devices.
        </p>
        <div className="mt-6 flex items-start gap-2 text-xs text-slate-500">
          <ShieldCheck className="mt-0.5 h-4 w-4 shrink-0 text-emerald-500" />
          We only store the Google account details needed to identify you: name, email and avatar.
          You can delete your account and data at any time.
        </div>
      </div>

      <Card className="w-full max-w-md p-6 sm:p-8">
        <h2 className="text-lg font-semibold">Sign in to SupplyPrep</h2>
        <p className="mt-1 text-sm text-slate-500">Use your Google account to continue.</p>

        <Button className="mt-6 w-full" size="lg" onClick={googleSignIn}>
          <GoogleIcon /> Continue with Google
        </Button>

        {providers === null && (
          <div className="mt-4 flex justify-center"><Spinner /></div>
        )}

        {providers && !providers.google && (
          <div className="mt-4 flex items-start gap-2 rounded-lg bg-amber-50 p-3 text-xs leading-5 text-amber-800 dark:bg-amber-950/40 dark:text-amber-200">
            <AlertCircle className="mt-0.5 h-4 w-4 shrink-0" />
            <span>
              Google sign-in is not configured on this deployment. An administrator must add
              <code className="mx-1 rounded bg-amber-100 px-1 dark:bg-amber-900">GOOGLE_CLIENT_ID</code>
              and
              <code className="mx-1 rounded bg-amber-100 px-1 dark:bg-amber-900">GOOGLE_CLIENT_SECRET</code>
              to the server environment.
            </span>
          </div>
        )}

        {providers?.dev && (
          <div className="mt-6 border-t border-dashed border-slate-200 pt-6 dark:border-slate-700">
            <div className="mb-3 flex items-center gap-2">
              <Mail className="h-4 w-4 text-slate-400" />
              <p className="text-xs font-medium uppercase tracking-wide text-slate-500">
                Development sign-in
              </p>
              <Badge tone="amber">local only</Badge>
            </div>
            <form onSubmit={devSignIn} className="space-y-3">
              <input
                type="email" required value={email} onChange={(e) => setEmail(e.target.value)}
                placeholder="you@example.com"
                className="w-full rounded-lg border border-slate-200 bg-white px-3 py-2 text-sm outline-none focus:ring-2 focus:ring-indigo-500 dark:border-slate-700 dark:bg-slate-900"
              />
              <input
                value={name} onChange={(e) => setName(e.target.value)}
                placeholder="Display name (optional)"
                className="w-full rounded-lg border border-slate-200 bg-white px-3 py-2 text-sm outline-none focus:ring-2 focus:ring-indigo-500 dark:border-slate-700 dark:bg-slate-900"
              />
              <Button type="submit" variant="outline" className="w-full" loading={busy}>
                Continue with email (dev)
              </Button>
            </form>
            <p className="mt-2 text-[11px] text-slate-400">
              Disabled automatically in production. Not a replacement for Google OAuth.
            </p>
          </div>
        )}

        {error && (
          <div className="mt-4 rounded-lg bg-rose-50 p-3 text-xs leading-5 text-rose-700 dark:bg-rose-950/40 dark:text-rose-300">
            {error}
          </div>
        )}

        <p className="mt-6 text-center text-[11px] leading-5 text-slate-400">
          By continuing you agree to the{" "}
          <a href="/terms" className="underline hover:text-slate-600">Terms of Use</a> and{" "}
          <a href="/privacy" className="underline hover:text-slate-600">Privacy Policy</a>.
        </p>
      </Card>
    </div>
  );
}
