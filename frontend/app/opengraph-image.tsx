import { ImageResponse } from "next/og";
import { BRAND } from "@/lib/brand";

export const alt = BRAND.name;
export const size = { width: 1200, height: 630 };
export const contentType = "image/png";

export default function Image() {
  return new ImageResponse(
    <div style={{ display: "flex", flexDirection: "column", justifyContent: "center", width: "100%", height: "100%",
      background: BRAND.navy, color: "white", padding: 95, borderBottom: `22px solid ${BRAND.blue}` }}>
      <div style={{ fontSize: 44, color: "#93C5FD", marginBottom: 28 }}>{BRAND.name}</div>
      <div style={{ fontSize: 76, fontWeight: 700, lineHeight: 1.1 }}>{BRAND.tagline}</div>
      <div style={{ fontSize: 28, color: "#CBD5E1", marginTop: 35 }}>KTU papers, syllabus and exam preparation</div>
    </div>,
    size,
  );
}
