"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import {
  Check, GraduationCap, LogOut, Mail, Pencil, ShieldCheck, UserRound, X,
} from "lucide-react";
import { api } from "@/lib/api";
import { useAuth } from "@/components/providers";
import { Badge, Button, Card, LoadingBlock } from "@/components/ui";
import type { Branch, Scheme } from "@/lib/types";

const SEMESTERS = [1, 2, 3, 4, 5, 6, 7, 8];

export default function ProfilePage() {
  const router = useRouter();
  const { user, loading, logout, refresh } = useAuth();
  const [schemes, setSchemes] = useState<Scheme[]>([]);
  const [branches, setBranches] = useState<Branch[]>([]);
  const [editing, setEditing] = useState(false);
  const [nameDraft, setNameDraft] = useState("");
  const [schemeId, setSchemeId] = useState<number | null>(null);
  const [branchId, setBranchId] = useState<number | null>(null);
  const [semester, setSemester] = useState<number | null>(null);
  const [saving, setSaving] = useState(false);
  const [saveError, setSaveError] = useState<string | null>(null);

  useEffect(() => {
    if (!loading && !user) router.replace("/login");
  }, [loading, user, router]);

  useEffect(() => {
    api<Scheme[]>("/api/catalog/schemes").then(setSchemes).catch(() => {});
  }, []);

  useEffect(() => {
    if (!schemeId) { setBranches([]); return; }
    api<Branch[]>(`/api/catalog/branches?scheme_id=${schemeId}`)
      .then(setBranches)
      .catch(() => setBranches([]));
  }, [schemeId]);

  useEffect(() => {
    if (!user) return;
    setSchemeId(user.preferred_scheme_id ?? null);
    setBranchId(user.preferred_branch_id ?? null);
    setSemester(user.preferred_semester ?? null);
  }, [user]);

  if (loading || !user) {
    return <div className="mx-auto min-w-0 max-w-4xl px-3 py-12"><LoadingBlock /></div>;
  }

  const schemeLabel = schemes.find((s) => s.id === schemeId)?.name
    ?? (schemeId ? `#${schemeId}` : "Not selected");
  const branchLabel = branches.find((b) => b.id === branchId)?.name
    ?? (branchId ? `#${branchId}` : "Not selected");

  const startEditing = () => {
    setNameDraft(user.name);
    setSchemeId(user.preferred_scheme_id ?? null);
    setBranchId(user.preferred_branch_id ?? null);
    setSemester(user.preferred_semester ?? null);
    setSaveError(null);
    setEditing(true);
  };

  const cancelEditing = () => {
    setEditing(false);
    setSaveError(null);
    setSchemeId(user.preferred_scheme_id ?? null);
    setBranchId(user.preferred_branch_id ?? null);
    setSemester(user.preferred_semester ?? null);
  };

  const saveProfile = async () => {
    setSaving(true);
    setSaveError(null);
    try {
      await api("/api/me/profile", {
        method: "PATCH",
        json: { name: nameDraft.trim() },
      });
      if (schemeId && branchId) {
        const query = new URLSearchParams({
          scheme_id: String(schemeId),
          branch_id: String(branchId),
        });
        if (semester) query.set("semester", String(semester));
        await api(`/api/me/onboarding?${query.toString()}`, { method: "PUT" });
      }
      await refresh();
      setEditing(false);
    } catch (err) {
      setSaveError(err instanceof Error ? err.message : "Could not save profile");
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="mx-auto min-w-0 max-w-4xl px-3 py-8 sm:px-6">
      <h1 className="text-2xl font-bold tracking-heading text-ink">Profile</h1>
      <p className="mt-1 text-[13px] text-ink-secondary">
        Your account and academic preferences.
      </p>

      <Card className="mt-5 p-5 sm:p-6">
        <div className="flex flex-wrap items-center gap-4">
          <span className="flex h-14 w-14 items-center justify-center rounded-full bg-brand-info text-xl font-semibold text-brand">
            {user.name.slice(0, 1).toUpperCase()}
          </span>
          <div className="min-w-0 flex-1">
            {editing ? (
              <input
                value={nameDraft}
                onChange={(event) => setNameDraft(event.target.value)}
                maxLength={120}
                autoFocus
                aria-label="Display name"
                className="h-9 w-full max-w-sm rounded-md border border-line bg-surface px-3 text-sm text-ink focus:border-brand focus:outline-none"
              />
            ) : (
              <h2 className="truncate text-lg font-semibold text-ink">{user.name}</h2>
            )}
            <p className="mt-0.5 flex items-center gap-1.5 truncate text-[13px] text-ink-secondary">
              <Mail className="h-3.5 w-3.5 shrink-0" /> {user.email}
            </p>
            <p className="mt-1 text-[12px] text-ink-muted">
              Email is managed by your Google account.
            </p>
          </div>
          <Badge tone={user.role === "admin" ? "green" : "indigo"} className="ml-auto">
            {user.role === "admin" ? <ShieldCheck className="h-3 w-3" /> : <UserRound className="h-3 w-3" />}
            {user.role}
          </Badge>
        </div>

        {saveError && (
          <p className="mt-3 rounded-md bg-bad-bg px-3 py-2 text-[12px] text-bad-text">{saveError}</p>
        )}

        <div className="mt-6 grid gap-3 border-t border-line pt-5 sm:grid-cols-3">
          <div>
            <p className="text-[12px] uppercase tracking-wide text-ink-muted">Scheme</p>
            {editing ? (
              <select
                value={schemeId ?? ""}
                onChange={(event) => {
                  const value = event.target.value ? Number(event.target.value) : null;
                  setSchemeId(value);
                  setBranchId(null);
                }}
                aria-label="Scheme"
                className="mt-1 h-9 w-full rounded-md border border-line bg-surface px-2 text-[13px] text-ink focus:border-brand focus:outline-none"
              >
                <option value="">Not selected</option>
                {schemes.map((scheme) => (
                  <option key={scheme.id} value={scheme.id}>{scheme.name}</option>
                ))}
              </select>
            ) : (
              <p className="mt-1 flex items-center gap-1.5 text-[13px] font-medium text-ink">
                <GraduationCap className="h-3.5 w-3.5 text-brand" /> {schemeLabel}
              </p>
            )}
          </div>
          <div>
            <p className="text-[12px] uppercase tracking-wide text-ink-muted">Branch</p>
            {editing ? (
              <select
                value={branchId ?? ""}
                onChange={(event) => setBranchId(event.target.value ? Number(event.target.value) : null)}
                aria-label="Branch"
                disabled={!schemeId}
                className="mt-1 h-9 w-full rounded-md border border-line bg-surface px-2 text-[13px] text-ink focus:border-brand focus:outline-none disabled:opacity-50"
              >
                <option value="">Not selected</option>
                {branches.map((branch) => (
                  <option key={branch.id} value={branch.id}>{branch.name}</option>
                ))}
              </select>
            ) : (
              <p className="mt-1 text-[13px] font-medium text-ink">{branchLabel}</p>
            )}
          </div>
          <div>
            <p className="text-[12px] uppercase tracking-wide text-ink-muted">Semester</p>
            {editing ? (
              <select
                value={semester ?? ""}
                onChange={(event) => setSemester(event.target.value ? Number(event.target.value) : null)}
                aria-label="Semester"
                className="mt-1 h-9 w-full rounded-md border border-line bg-surface px-2 text-[13px] text-ink focus:border-brand focus:outline-none"
              >
                <option value="">Not selected</option>
                {SEMESTERS.map((number) => (
                  <option key={number} value={number}>S{number}</option>
                ))}
              </select>
            ) : (
              <p className="mt-1 text-[13px] font-medium text-ink">
                {semester ? `S${semester}` : "Not selected"}
              </p>
            )}
          </div>
        </div>

        <div className="mt-6 flex flex-wrap gap-2 border-t border-line pt-5">
          {editing ? (
            <>
              <Button size="sm" loading={saving} disabled={!nameDraft.trim()} onClick={() => void saveProfile()}>
                <Check className="h-3.5 w-3.5" /> Save changes
              </Button>
              <Button size="sm" variant="ghost" onClick={cancelEditing}>
                <X className="h-3.5 w-3.5" /> Cancel
              </Button>
            </>
          ) : (
            <>
              <Link href="/dashboard"><Button size="sm">Back to dashboard</Button></Link>
              <Button size="sm" variant="outline" onClick={startEditing}>
                <Pencil className="h-3.5 w-3.5" /> Edit profile
              </Button>
              <Link href="/supply">
                <Button size="sm" variant="outline">Manage supply subjects</Button>
              </Link>
              <Link href="/subjects"><Button size="sm" variant="outline">Browse subjects</Button></Link>
              <Button size="sm" variant="ghost" onClick={() => void logout()}>
                <LogOut className="h-3.5 w-3.5" /> Sign out
              </Button>
            </>
          )}
        </div>
      </Card>
    </div>
  );
}
