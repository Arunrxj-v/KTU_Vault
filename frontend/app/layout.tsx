import type { Metadata } from "next";
import "./globals.css";
import { AuthProvider, ThemeProvider } from "@/components/providers";
import { Navbar } from "@/components/navbar";
import { Footer } from "@/components/footer";

export const metadata: Metadata = {
  title: {
    default: "KTU SupplyPrep — Clear Your Backlogs",
    template: "%s · KTU SupplyPrep",
  },
  description:
    "Supplementary examination preparation for KTU B.Tech students: previous year questions, syllabus-linked answers, important questions, predicted papers and progress tracking.",
};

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
