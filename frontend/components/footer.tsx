import Link from "next/link";
import { GraduationCap } from "lucide-react";

export function Footer() {
  return (
    <footer className="mt-16 border-t border-slate-200 bg-white dark:border-slate-800 dark:bg-slate-950">
      <div className="mx-auto grid max-w-7xl gap-8 px-4 py-10 sm:px-6 md:grid-cols-4">
        <div className="md:col-span-2">
          <div className="flex items-center gap-2">
            <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-indigo-600 text-white">
              <GraduationCap className="h-4 w-4" />
            </span>
            <span className="font-semibold">KTU SupplyPrep</span>
          </div>
          <p className="mt-3 max-w-md text-sm text-slate-500">
            Supplementary examination preparation for APJ Abdul Kalam Technological University
            students: real previous papers, syllabus-linked answers and evidence-based practice.
          </p>
          <p className="mt-3 text-xs text-slate-400">
            Not affiliated with or endorsed by KTU. Question papers remain the property of the
            university.
          </p>
        </div>
        <div>
          <h4 className="text-xs font-semibold uppercase tracking-wide text-slate-400">Platform</h4>
          <ul className="mt-3 space-y-2 text-sm text-slate-600 dark:text-slate-300">
            <li><Link href="/dashboard" className="hover:text-indigo-600">Dashboard</Link></li>
            <li><Link href="/subjects" className="hover:text-indigo-600">Subjects</Link></li>
          </ul>
        </div>
        <div>
          <h4 className="text-xs font-semibold uppercase tracking-wide text-slate-400">Legal</h4>
          <ul className="mt-3 space-y-2 text-sm text-slate-600 dark:text-slate-300">
            <li><Link href="/privacy" className="hover:text-indigo-600">Privacy Policy</Link></li>
            <li><Link href="/terms" className="hover:text-indigo-600">Terms of Use</Link></li>
          </ul>
        </div>
      </div>
      <div className="border-t border-slate-100 py-4 text-center text-xs text-slate-400 dark:border-slate-900">
        © {new Date().getFullYear()} KTU SupplyPrep · Academic data sourced from public KTU materials
      </div>
    </footer>
  );
}
