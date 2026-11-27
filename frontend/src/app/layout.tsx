import type { Metadata } from "next";
import {
  Inter,
  Kantumruy_Pro,
  Noto_Serif_Khmer,
  Plus_Jakarta_Sans,
} from "next/font/google";
import "./globals.css";

const kantumruyPro = Kantumruy_Pro({
  subsets: ["khmer", "latin"],
  weight: ["400", "500", "600", "700"],
  variable: "--font-khmer-sans",
  display: "swap",
});

const notoSerifKhmer = Noto_Serif_Khmer({
  subsets: ["khmer"],
  weight: ["500", "600", "700"],
  variable: "--font-khmer-serif",
  display: "swap",
});

const plusJakartaSans = Plus_Jakarta_Sans({
  subsets: ["latin"],
  weight: ["500", "600", "700"],
  variable: "--font-en-heading",
  display: "swap",
});

const inter = Inter({
  subsets: ["latin"],
  weight: ["400", "500", "600", "700"],
  variable: "--font-en-sans",
  display: "swap",
});

export const metadata: Metadata = {
  title: "KhmerGov Copilot — AI Public Service & Document Navigator",
  description:
    "Cambodia Digital Public Service Assistant (CamDX & DataEF Integrated) — Bilingual KH/EN navigator and AI document pre-check.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="km"
      data-lang="kh"
      suppressHydrationWarning
      className={`${kantumruyPro.variable} ${notoSerifKhmer.variable} ${plusJakartaSans.variable} ${inter.variable}`}
    >
      <body className="min-h-screen antialiased selection:bg-[#1B4D89] selection:text-white">
        {children}
      </body>
    </html>
  );
}
