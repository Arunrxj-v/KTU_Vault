import Link from "next/link";
import { BRAND } from "@/lib/brand";
import { pageMetadata } from "@/lib/public";

export const generateMetadata = () => pageMetadata("About", "Academic verification and contact information.", "/about", false);

export default function About() {
  const contact = process.env.PUBLIC_CONTACT_EMAIL?.trim();
  return <article className="mx-auto max-w-3xl space-y-5 px-4 py-12">
    <h1 className="text-3xl font-bold">About {BRAND.name}</h1>
    <p>KTU Mate is an independent study platform for students of APJ Abdul Kalam Technological University in Kerala.</p>
    <h2 className="text-xl font-semibold">Academic verification</h2>
    <p>Public papers require verified extraction, documented provenance and distribution approval. Solutions may be AI-assisted and require human verification before publication. Exam frequency describes the published historical sample.</p>
    <h2 className="text-xl font-semibold">Corrections, contact and copyright</h2>
    <p>Include the page URL, the relevant question or resource, and evidence of the issue. For a copyright request, include details identifying the work and your relationship to the rights holder.</p>
    {contact && /^[\w.+-]+@[\w.-]+\.[a-z]{2,}$/i.test(contact) ?
      <a className="text-link underline" href={`mailto:${contact}`}>{contact}</a> :
      <p>The public contact address will be listed here before launch.</p>}
    <p><Link href="/privacy" className="text-link">Privacy policy</Link> · <Link href="/terms" className="text-link">Terms of use</Link></p>
  </article>;
}
