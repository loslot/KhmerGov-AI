"use client";

import React from "react";
import { ExternalLink, Shield } from "lucide-react";
import { LanguageCode } from "@/types/civic";
import { pickText } from "@/lib/i18n";

export function Footer({ language }: { language: LanguageCode }) {
  return (
    <footer className="no-print mt-12 border-t-[3px] border-[#C59B27] bg-[#0A2540] text-slate-300">
      <div className="mx-auto flex max-w-7xl flex-col gap-4 px-4 py-7 text-xs sm:px-6 md:flex-row md:items-center md:justify-between">
        <div className="space-y-1">
          <div className="flex items-center gap-2 font-semibold text-white">
            <Shield className="h-4 w-4 text-[#C59B27]" />
            <span>
              KhmerGov Copilot —{" "}
              {pickText(
                language,
                "ជំនួយការសេវាសាធារណៈឌីជីថលកម្ពុជា",
                "Cambodia Digital Public Service Assistant"
              )}
            </span>
          </div>
          <p className="text-slate-400">
            {pickText(
              language,
              "បង្កើតឡើងសម្រាប់ CamDX Hackathon 2026 • រួមបញ្ចូលទិន្នន័យ DataEF, CamDX Single Portal និង Gemini AI",
              "Built for CamDX Hackathon 2026 • Integrated with MEF DataEF Open API, CamDX Single Portal, & Gemini 2.5 Flash"
            )}
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-4">
          <a
            href="https://www.registrationservices.gov.kh"
            target="_blank"
            rel="noreferrer"
            className="inline-flex items-center gap-1 text-slate-200 hover:text-[#FDE68A]"
          >
            <span>CamDX Single Portal</span>
            <ExternalLink className="h-3 w-3" />
          </a>
          <a
            href="https://data.mef.gov.kh"
            target="_blank"
            rel="noreferrer"
            className="inline-flex items-center gap-1 text-slate-200 hover:text-[#FDE68A]"
          >
            <span>MEF DataEF</span>
            <ExternalLink className="h-3 w-3" />
          </a>
          <a
            href="https://www.tax.gov.kh"
            target="_blank"
            rel="noreferrer"
            className="inline-flex items-center gap-1 text-slate-200 hover:text-[#FDE68A]"
          >
            <span>GDT e-Filing</span>
            <ExternalLink className="h-3 w-3" />
          </a>
        </div>
      </div>
    </footer>
  );
}
