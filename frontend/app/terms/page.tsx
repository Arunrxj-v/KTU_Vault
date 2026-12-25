export const metadata = { title: "Terms of Use" };

export default function TermsPage() {
  return (
    <div className="mx-auto max-w-3xl px-4 py-12 sm:px-6">
      <h1 className="text-3xl font-bold tracking-tight">Terms of Use</h1>
      <p className="mt-2 text-sm text-ink-secondary">Last updated: December 2026</p>
      <div className="mt-8 space-y-6 text-sm leading-7 text-ink-secondary dark:text-slate-300">
        <section>
          <h2 className="text-base font-semibold text-slate-900 dark:text-slate-100">Study support, not official advice</h2>
          <p className="mt-2">KTU Vault is an independent study aid. It is not affiliated with,
            endorsed by, or operated by APJ Abdul Kalam Technological University. Answers are
            AI-assisted and are not official KTU answer keys. Predicted papers are practice material
            and do not guarantee what will appear in any examination.</p>
        </section>
        <section>
          <h2 className="text-base font-semibold text-slate-900 dark:text-slate-100">Acceptable use</h2>
          <p className="mt-2">Use the platform for personal study. Do not scrape, redistribute the
            compiled dataset, attempt to access other users&apos; data, or interfere with the service.</p>
        </section>
        <section>
          <h2 className="text-base font-semibold text-slate-900 dark:text-slate-100">Content and copyright</h2>
          <p className="mt-2">Question papers and syllabi remain the property of KTU and their original
            authors. They are presented for study purposes with source attribution. AI-generated answers
            are provided for personal educational use.</p>
        </section>
        <section>
          <h2 className="text-base font-semibold text-slate-900 dark:text-slate-100">No warranty</h2>
          <p className="mt-2">The service is provided &quot;as is&quot;. We do not warrant that extracted
            questions, answers or predictions are error-free. Always cross-check with official KTU
            materials and your faculty.</p>
        </section>
        <section>
          <h2 className="text-base font-semibold text-slate-900 dark:text-slate-100">Account</h2>
          <p className="mt-2">You are responsible for activity under your account. You may delete your
            account and associated study data at any time.</p>
        </section>
      </div>
    </div>
  );
}
