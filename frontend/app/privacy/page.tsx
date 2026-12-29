import { AnalyticsPreference } from "@/components/public-analytics";

export const dynamic = "force-dynamic";
export const metadata = { title: "Privacy Policy" };

export default function PrivacyPage() {
  return (
    <div className="mx-auto max-w-3xl px-4 py-12 sm:px-6">
      <h1 className="text-3xl font-bold tracking-tight">Privacy Policy</h1>
      <p className="mt-2 text-sm text-ink-secondary">Draft for owner review</p>
      <div className="mt-8 space-y-6 text-sm leading-7 text-ink-secondary dark:text-slate-300">
        <section>
          <h2 className="text-base font-semibold text-slate-900 dark:text-slate-100">What we collect</h2>
          <p className="mt-2">When you sign in with Google we receive your name, email address and profile
            picture. We store your study activity: selected subjects, question progress, bookmarks,
            revision schedule and mock exam attempts.</p>
        </section>
        <section>
          <h2 className="text-base font-semibold text-slate-900 dark:text-slate-100">How it is used</h2>
          <p className="mt-2">Your data is used only to provide and sync your study progress across devices.
            We do not sell personal data, show behavioural advertising, or share your progress with other users.</p>
        </section>
        <section>
          <h2 className="text-base font-semibold text-slate-900 dark:text-slate-100">Cookies</h2>
          <p className="mt-2">A single secure, HTTP-only session cookie keeps you signed in. No advertising
            or third-party tracking cookies are used.</p>
          {process.env.PUBLIC_ANALYTICS === "true" && <>
            <p>Optional usage analytics record action types and a broad arrival channel without account identifiers or full URLs.</p>
            <AnalyticsPreference />
          </>}
        </section>
        <section>
          <h2 className="text-base font-semibold text-slate-900 dark:text-slate-100">Academic documents</h2>
          <p className="mt-2">Question papers and syllabi are publicly available university documents.
            They are stored with their source URLs and checksums. They are not personal data.</p>
        </section>
        <section>
          <h2 className="text-base font-semibold text-slate-900 dark:text-slate-100">Retention and deletion</h2>
          <p className="mt-2">You can delete your account from your profile settings. Account deletion
            removes your profile, progress, bookmarks, revision schedule and mock exams. Inactive
            session cookies expire after 30 days.</p>
        </section>
        <section>
          <h2 className="text-base font-semibold text-slate-900 dark:text-slate-100">AI processing</h2>
          <p className="mt-2">Answers are generated and cached from academic source material. Your personal
            data is not sent to AI providers for training. Mock exam free-text answers stay in your own
            account and are only used to compute your own estimate.</p>
        </section>
        <section>
          <h2 className="text-base font-semibold text-slate-900 dark:text-slate-100">Contact</h2>
          <p className="mt-2">For privacy requests, contact the administrator of this deployment.</p>
        </section>
      </div>
    </div>
  );
}
