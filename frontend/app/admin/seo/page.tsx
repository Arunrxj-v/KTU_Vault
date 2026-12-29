"use client";

import { useEffect, useState } from "react";
import { api } from "@/lib/api";

type Diagnostics = {
  directory_pages: number; eligible_subjects: number;
  history: { document_id: number; at: string; decision: string }[];
  paper_states: Record<string, number>; schemes: Record<string, number>; branches: Record<string, number>;
};

export default function SeoAdmin() {
  const [data, setData] = useState<Diagnostics>();
  const [failed, setFailed] = useState(false);
  const [notice, setNotice] = useState("");
  const [saving, setSaving] = useState(false);

  async function updateRights(form: FormData) {
    setSaving(true);
    setNotice("");
    try {
      const id = Number(form.get("document_id"));
      await api(`/api/admin/seo/documents/${id}/rights`, {
        method: "PUT",
        json: { publish: form.get("publish") === "approve",
          redistribution: form.has("redistribution"), evidence: form.get("evidence") },
      });
      setData(await api<Diagnostics>("/api/admin/seo"));
      setNotice("Rights decision recorded.");
    } catch (error) {
      setNotice(error instanceof Error ? error.message : "Could not record the decision.");
    } finally {
      setSaving(false);
    }
  }
  useEffect(() => {
    let active = true;
    api<Diagnostics>("/api/admin/seo").then((result) => active && setData(result))
      .catch(() => active && setFailed(true));
    return () => { active = false; };
  }, []);
  return <div className="mx-auto max-w-4xl space-y-5 px-4 py-10">
    <h1 className="text-3xl font-bold">Academic publication readiness</h1>
    {failed ? <p>Administrator access is required or diagnostics are temporarily unavailable.</p> : !data ? <p role="status">Loading…</p> : <>
      <p>{data.eligible_subjects} eligible subjects · {data.directory_pages} directory pages</p>
      {([["Paper eligibility", data.paper_states], ["Subjects by scheme", data.schemes],
        ["Subjects by branch", data.branches]] as const).map(([label, rows]) =>
        <section key={label} className="space-y-2 rounded-xl border border-line bg-paper p-5">
          <h2 className="text-xl font-semibold">{label}</h2>
          <dl>{Object.entries(rows).map(([name, count]) =>
            <div className="flex justify-between gap-4 border-b border-line py-2" key={name}><dt>{name}</dt><dd>{count}</dd></div>)}</dl>
        </section>)}
      <section className="space-y-3 rounded-xl border border-line bg-paper p-5">
        <h2 className="text-xl font-semibold">Source distribution rights</h2>
        <form action={updateRights} className="grid max-w-xl gap-3">
          <label>Source document ID <input required name="document_id" min={1} type="number" className="border bg-paper p-1" /></label>
          <label>Decision <select name="publish" className="border bg-paper p-1">
            <option value="withdraw">Withdraw permission</option>
            <option value="approve">Approve for public display</option>
          </select></label>
          <label><input type="checkbox" name="redistribution" /> Also authorise access to the original resource</label>
          <label className="grid gap-1">Evidence
            <textarea name="evidence" minLength={12} maxLength={1200} required className="rounded border bg-paper p-2" />
          </label>
          <button type="submit" disabled={saving} className="rounded bg-brand px-3 py-2 text-white">Record rights decision</button>
          <p role="status">{notice}</p>
        </form>
      </section>
      <section className="space-y-3 rounded-xl border border-line bg-paper p-5">
        <h2 className="text-xl font-semibold">Recent rights decisions</h2>
        {data.history.length ? <ul className="space-y-2">
          {data.history.map((entry, i) => <li key={i}>Source {entry.document_id} · {entry.decision === "public_approved" ? "Approved" : "Withdrawn"} · <time dateTime={entry.at}>{new Date(entry.at).toLocaleString()}</time></li>)}
        </ul> : <p>No rights decisions recorded.</p>}
      </section>
    </>}
  </div>;
}
