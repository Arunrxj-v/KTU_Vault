import { notFound, permanentRedirect } from "next/navigation";
import { AcademicContent } from "@/components/academic";
import { academicPage, pageMetadata } from "@/lib/public";

type Props = {
  params: Promise<{ segments?: string[] }>;
  searchParams: Promise<{ marks?: string }>;
};

async function resolve(params: Props["params"]) {
  const { segments = [] } = await params;
  if (segments.length > 5 || segments.some((value) => !/^[a-z0-9-]{1,120}$/i.test(value))) notFound();
  const requested = ["/ktu", ...segments].join("/");
  const item = await academicPage(requested.toLowerCase());
  if (!item) notFound();
  if (requested !== item.path) permanentRedirect(item.path);
  return item;
}

export async function generateMetadata({ params, searchParams }: Props) {
  const item = await resolve(params);
  return pageMetadata(item.title, item.description!, item.path, !Object.keys(await searchParams).length);
}

export default async function Page({ params, searchParams }: Props) {
  const item = await resolve(params);
  const marks = Number((await searchParams).marks);
  return <AcademicContent page={item} marks={Number.isInteger(marks) && marks > 0 ? marks : undefined} />;
}
