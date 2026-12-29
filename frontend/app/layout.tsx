import type { Metadata, Viewport } from "next";
import "./globals.css";
import { BRAND } from "@/lib/brand";
import { publicOrigin } from "@/lib/public";
import { AuthProvider, ThemeProvider } from "@/components/providers";
import { Navbar } from "@/components/navbar";
import { Footer } from "@/components/footer";

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
};

export function generateMetadata(): Metadata {
  const origin = publicOrigin();
  return {
    title: { default: BRAND.name, template: `%s | ${BRAND.name}` },
    description: BRAND.tagline,
    metadataBase: origin ? new URL(origin) : undefined,
    robots: { index: false, follow: true },
    verification: { google: process.env.GOOGLE_SITE_VERIFICATION },
  };
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className="flex min-h-screen flex-col">
        <ThemeProvider>
          <AuthProvider>
            <Navbar />
            <main className="flex-1">{children}</main>
            <Footer />
          </AuthProvider>
        </ThemeProvider>
      </body>
    </html>
  );
}
