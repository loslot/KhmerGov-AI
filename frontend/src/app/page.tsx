"use client";

import React, { useEffect, useState } from "react";
import { ActiveTab, Header } from "@/components/Header";
import { Footer } from "@/components/Footer";
import { ServiceNavigatorTab } from "@/components/ServiceNavigatorTab";
import { DocumentPreCheckTab } from "@/components/DocumentPreCheckTab";
import { OpenDataExplorerTab } from "@/components/OpenDataExplorerTab";
import { ExchangeRateResponse, LanguageCode } from "@/types/civic";
import { getExchangeRate } from "@/lib/api";

const STORAGE_LANG_KEY = "khmergov_language";

export default function HomePage() {
  const [language, setLanguage] = useState<LanguageCode>("kh");
  const [activeTab, setActiveTab] = useState<ActiveTab>("navigator");
  const [exchangeRate, setExchangeRate] = useState<ExchangeRateResponse | null>(
    null
  );
  const [precheckServiceId, setPrecheckServiceId] = useState<string>(
    "camdx_sme_registration"
  );

  // Restore language preference from localStorage
  useEffect(() => {
    try {
      const saved = localStorage.getItem(STORAGE_LANG_KEY);
      if (saved === "en" || saved === "kh") {
        setLanguage(saved);
      }
    } catch {
      // Ignore storage unavailable
    }
  }, []);

  // Sync document language attribute & localStorage
  useEffect(() => {
    document.documentElement.setAttribute(
      "lang",
      language === "kh" ? "km" : "en"
    );
    document.documentElement.setAttribute("data-lang", language);
    try {
      localStorage.setItem(STORAGE_LANG_KEY, language);
    } catch {
      // Ignore
    }
  }, [language]);

  // Fetch live NBC exchange rate from DataEF via backend
  useEffect(() => {
    getExchangeRate()
      .then(setExchangeRate)
      .catch(() => {
        setExchangeRate({
          currency_pair: "USD/KHR",
          rate_khr: 4050,
          effective_date: new Date().toISOString().slice(0, 10),
          source: "NBC Reference Fallback",
          is_live: false,
        });
      });
  }, []);

  const handleGoToPrecheck = (serviceId: string) => {
    setPrecheckServiceId(serviceId);
    setActiveTab("precheck");
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  return (
    <div className="flex min-h-screen flex-col bg-[#F4F6F9]">
      <Header
        language={language}
        onLanguageChange={setLanguage}
        activeTab={activeTab}
        onTabChange={setActiveTab}
        exchangeRate={exchangeRate}
      />

      <main className="mx-auto w-full max-w-7xl flex-1 px-4 py-6 sm:px-6">
        {activeTab === "navigator" && (
          <ServiceNavigatorTab
            language={language}
            onSelectServiceForPrecheck={handleGoToPrecheck}
          />
        )}
        {activeTab === "precheck" && (
          <DocumentPreCheckTab
            language={language}
            initialServiceId={precheckServiceId}
          />
        )}
        {activeTab === "opendata" && (
          <OpenDataExplorerTab language={language} />
        )}
      </main>

      <Footer language={language} />
    </div>
  );
}
