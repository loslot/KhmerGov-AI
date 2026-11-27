"use client";

import React from "react";
import {
  Database,
  FileCheck2,
  Compass,
  RefreshCw,
  ShieldCheck,
} from "lucide-react";
import { ExchangeRateResponse, LanguageCode } from "@/types/civic";
import { UI_TEXT, pickText } from "@/lib/i18n";

export type ActiveTab = "navigator" | "precheck" | "opendata";

interface HeaderProps {
  language: LanguageCode;
  onLanguageChange: (lang: LanguageCode) => void;
  activeTab: ActiveTab;
  onTabChange: (tab: ActiveTab) => void;
  exchangeRate: ExchangeRateResponse | null;
}

export function Header({
  language,
  onLanguageChange,
  activeTab,
  onTabChange,
  exchangeRate,
}: HeaderProps) {
  const rateText = exchangeRate
    ? `1 USD = ${exchangeRate.rate_khr.toLocaleString("en-US")} KHR`
    : "1 USD = 4,050 KHR";

  return (
    <header className="no-print sticky top-0 z-40 shadow-sm">
      {/* Official Trust Strip / Sub-Header */}
      <div className="bg-[#0F294A] text-slate-100 border-b border-white/10">
        <div className="mx-auto flex max-w-7xl flex-wrap items-center justify-between gap-2 px-4 py-1.5 text-xs sm:px-6">
          <div className="flex items-center gap-2">
            <ShieldCheck className="h-3.5 w-3.5 shrink-0 text-[#C59B27]" />
            <span className="font-medium tracking-wide text-slate-200">
              {UI_TEXT.trustStrip}
            </span>
          </div>

          <div className="flex items-center gap-2">
            <span className="inline-flex items-center gap-1.5 rounded-full bg-white/10 px-2.5 py-0.5 text-[11px] font-medium text-slate-100 tabular-nums">
              <RefreshCw className="h-3 w-3 text-[#C59B27]" />
              <span>
                {pickText(
                  language,
                  UI_TEXT.nbcRateLabel.kh,
                  UI_TEXT.nbcRateLabel.en
                )}
                : {rateText}
              </span>
              <span
                className={`ml-1 rounded px-1.5 py-0.2 text-[10px] font-semibold ${
                  exchangeRate?.is_live
                    ? "bg-[#DCFCE7] text-[#15803D]"
                    : "bg-[#FEF3C7] text-[#B45309]"
                }`}
              >
                {exchangeRate?.is_live
                  ? pickText(language, UI_TEXT.liveTag.kh, UI_TEXT.liveTag.en)
                  : pickText(
                      language,
                      UI_TEXT.fallbackTag.kh,
                      UI_TEXT.fallbackTag.en
                    )}
              </span>
            </span>
          </div>
        </div>
      </div>

      {/* Main Institutional Navy Header */}
      <div className="bg-[#0A2540] text-white border-b-[3px] border-[#C59B27]">
        <div className="mx-auto flex max-w-7xl flex-col gap-3 px-4 py-3.5 sm:px-6 lg:flex-row lg:items-center lg:justify-between">
          {/* Custom Cambodia Civic-Tech Emblem & Brand */}
          <div className="flex items-center justify-between gap-4">
            <div className="flex items-center gap-3">
              <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-[#0F294A] ring-1 ring-[#C59B27]/60 shadow-inner">
                <svg
                  viewBox="0 0 40 40"
                  className="h-8 w-8"
                  aria-label="KhmerGov Copilot Emblem"
                >
                  <path
                    d="M20 3L6 9v10c0 9.1 6 16.5 14 18.5C28 35.5 34 28.1 34 19V9L20 3z"
                    fill="#1B4D89"
                    stroke="#C59B27"
                    strokeWidth="2"
                  />
                  <path
                    d="M20 9l-7 7h3v8h8v-8h3l-7-7z"
                    fill="#FFFFFF"
                    opacity="0.95"
                  />
                  <circle cx="20" cy="28" r="2.2" fill="#C59B27" />
                </svg>
              </div>
              <div>
                <div className="flex items-center gap-2">
                  <h1 className="font-heading-en text-lg font-bold tracking-tight text-white sm:text-xl">
                    KhmerGov Copilot
                  </h1>
                  <span className="rounded-md border border-[#C59B27]/50 bg-[#C59B27]/15 px-2 py-0.5 text-[11px] font-semibold text-[#FDE68A]">
                    CamDX 2026
                  </span>
                </div>
                <p
                  className={`text-xs text-slate-300 ${
                    language === "kh" ? "khmer-text" : ""
                  }`}
                >
                  {pickText(
                    language,
                    UI_TEXT.appSubtitle.kh,
                    UI_TEXT.appSubtitle.en
                  )}
                </p>
              </div>
            </div>

            {/* Mobile Language Switcher */}
            <div className="lg:hidden">
              <LanguageToggle
                language={language}
                onLanguageChange={onLanguageChange}
              />
            </div>
          </div>

          {/* Navigation Tabs & Desktop Language Switcher */}
          <div className="flex flex-wrap items-center justify-between gap-3">
            <nav
              aria-label="Primary sections"
              className="flex flex-1 flex-wrap items-center gap-1.5 sm:flex-initial"
            >
              <TabButton
                active={activeTab === "navigator"}
                onClick={() => onTabChange("navigator")}
                icon={<Compass className="h-4 w-4 shrink-0" />}
                label={pickText(
                  language,
                  UI_TEXT.tabs.navigator.kh,
                  UI_TEXT.tabs.navigator.en
                )}
              />
              <TabButton
                active={activeTab === "precheck"}
                onClick={() => onTabChange("precheck")}
                icon={<FileCheck2 className="h-4 w-4 shrink-0" />}
                label={pickText(
                  language,
                  UI_TEXT.tabs.precheck.kh,
                  UI_TEXT.tabs.precheck.en
                )}
              />
              <TabButton
                active={activeTab === "opendata"}
                onClick={() => onTabChange("opendata")}
                icon={<Database className="h-4 w-4 shrink-0" />}
                label={pickText(
                  language,
                  UI_TEXT.tabs.opendata.kh,
                  UI_TEXT.tabs.opendata.en
                )}
              />
            </nav>

            <div className="hidden lg:block">
              <LanguageToggle
                language={language}
                onLanguageChange={onLanguageChange}
              />
            </div>
          </div>
        </div>
      </div>
    </header>
  );
}

function TabButton({
  active,
  onClick,
  icon,
  label,
}: {
  active: boolean;
  onClick: () => void;
  icon: React.ReactNode;
  label: string;
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      className={`inline-flex min-h-[44px] items-center gap-2 rounded-lg px-3.5 py-2 text-sm font-semibold transition-colors ${
        active
          ? "bg-[#1B4D89] text-white ring-1 ring-[#C59B27]/70 shadow-sm"
          : "text-slate-200 hover:bg-white/10 hover:text-white"
      }`}
    >
      {icon}
      <span>{label}</span>
    </button>
  );
}

function LanguageToggle({
  language,
  onLanguageChange,
}: {
  language: LanguageCode;
  onLanguageChange: (lang: LanguageCode) => void;
}) {
  return (
    <div
      role="group"
      aria-label="Language switcher"
      className="inline-flex min-h-[44px] items-center rounded-full bg-[#0F294A] p-1 ring-1 ring-white/20"
    >
      <button
        type="button"
        onClick={() => onLanguageChange("kh")}
        className={`min-h-[36px] rounded-full px-3.5 py-1 text-xs font-semibold transition-all ${
          language === "kh"
            ? "bg-[#C59B27] text-[#0A2540] shadow-sm"
            : "text-slate-200 hover:text-white"
        }`}
      >
        ខ្មែរ (KH)
      </button>
      <button
        type="button"
        onClick={() => onLanguageChange("en")}
        className={`min-h-[36px] rounded-full px-3.5 py-1 text-xs font-semibold transition-all ${
          language === "en"
            ? "bg-[#C59B27] text-[#0A2540] shadow-sm"
            : "text-slate-200 hover:text-white"
        }`}
      >
        EN
      </button>
    </div>
  );
}
