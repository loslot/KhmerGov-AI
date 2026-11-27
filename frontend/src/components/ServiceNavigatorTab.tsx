"use client";

import React, { useEffect, useMemo, useRef, useState } from "react";
import {
  AlertTriangle,
  Building2,
  CheckCircle2,
  Clock,
  Coins,
  ExternalLink,
  FileText,
  Globe,
  Languages,
  Loader2,
  MapPin,
  Printer,
  Save,
  Search,
  Sparkles,
} from "lucide-react";
import {
  ChecklistResponse,
  LanguageCode,
  LocationRecord,
  LocationSelection,
  QuickServiceSummary,
  ServiceRoadmap,
} from "@/types/civic";
import { UI_TEXT, formatKhr, formatUsd, pickText } from "@/lib/i18n";
import {
  createChecklist,
  getLocations,
  getQuickServices,
  navigateService,
  updateChecklist,
} from "@/lib/api";

interface ServiceNavigatorTabProps {
  language: LanguageCode;
  onSelectServiceForPrecheck?: (serviceId: string) => void;
}

export function ServiceNavigatorTab({
  language,
  onSelectServiceForPrecheck,
}: ServiceNavigatorTabProps) {
  const [query, setQuery] = useState("");
  const [selectedServiceId, setSelectedServiceId] = useState<string>(
    "camdx_sme_registration"
  );
  const [quickServices, setQuickServices] = useState<QuickServiceSummary[]>([]);
  const [roadmap, setRoadmap] = useState<ServiceRoadmap | null>(null);
  const [loadingRoadmap, setLoadingRoadmap] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [sideBySide, setSideBySide] = useState(false);

  // Cascading DataEF Locations
  const [provinces, setProvinces] = useState<LocationRecord[]>([]);
  const [districts, setDistricts] = useState<LocationRecord[]>([]);
  const [communes, setCommunes] = useState<LocationRecord[]>([]);
  const [villages, setVillages] = useState<LocationRecord[]>([]);
  const [location, setLocation] = useState<LocationSelection>({});
  const [locationSource, setLocationSource] = useState<string>("");

  // Interactive Document Checklist + SQLite/Postgres Persistence
  const [checkedIds, setCheckedIds] = useState<string[]>([]);
  const [savedChecklist, setSavedChecklist] =
    useState<ChecklistResponse | null>(null);
  const [savingChecklist, setSavingChecklist] = useState(false);
  const requestSequence = useRef(0);

  // Initial load: quick services, provinces, default roadmap
  useEffect(() => {
    let active = true;
    async function init() {
      try {
        const [servicesRes, provRes] = await Promise.all([
          getQuickServices(),
          getLocations({ level: "province" }),
        ]);
        if (!active) return;
        setQuickServices(servicesRes);
        setProvinces(provRes.items);
        setLocationSource(provRes.source);
      } catch (err) {
        if (!active) return;
        setErrorMsg(
          err instanceof Error ? err.message : "Failed to connect to backend API."
        );
      }
    }
    init();
    return () => {
      active = false;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // Refresh roadmap OWSO / requested_language when user switches KH <-> EN if already loaded
  const runNavigate = async (
    customQuery: string,
    explicitServiceId?: string,
    overrideLocation?: LocationSelection,
    preserveChecklist = false
  ) => {
    const sequence = ++requestSequence.current;
    setLoadingRoadmap(true);
    setErrorMsg(null);
    if (!preserveChecklist) setSavedChecklist(null);
    try {
      const result = await navigateService({
        query: customQuery.trim() || "Cambodia public service guidance",
        service_id: explicitServiceId,
        language,
        location: overrideLocation ?? location,
      });
      if (sequence === requestSequence.current) {
        setRoadmap(result);
        if (!preserveChecklist) setCheckedIds([]);
      }
    } catch (err) {
      if (sequence === requestSequence.current) {
        setErrorMsg(
          err instanceof Error ? err.message : "Unable to load service roadmap."
        );
      }
    } finally {
      if (sequence === requestSequence.current) setLoadingRoadmap(false);
    }
  };

  // Re-fetch the active roadmap when the requested response language changes.
  useEffect(() => {
    runNavigate(
      query || "CamDX SME business registration",
      roadmap?.service_id || selectedServiceId,
      location,
      true
    );
    // State values intentionally describe the active request at language-change time.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [language]);

  // Cascading Location Handlers
  const handleProvinceChange = async (code: string) => {
    const match = provinces.find((p) => p.code === code);
    const nextLoc: LocationSelection = match
      ? {
          province_code: match.code,
          province_kh: match.name_kh,
          province_en: match.name_en,
        }
      : {};
    setLocation(nextLoc);
    setDistricts([]);
    setCommunes([]);
    setVillages([]);
    if (code) {
      try {
        const res = await getLocations({
          level: "district",
          province_code: code,
        });
        setDistricts(res.items);
      } catch {
        // Ignore transient dropdown error
      }
    }
    if (roadmap) {
      runNavigate(query || roadmap.title_en, roadmap.service_id, nextLoc);
    }
  };

  const handleDistrictChange = async (code: string) => {
    const match = districts.find((d) => d.code === code);
    const nextLoc: LocationSelection = {
      province_code: location.province_code,
      province_kh: location.province_kh,
      province_en: location.province_en,
      ...(match
        ? {
            district_code: match.code,
            district_kh: match.name_kh,
            district_en: match.name_en,
          }
        : {}),
    };
    setLocation(nextLoc);
    setCommunes([]);
    setVillages([]);
    if (code) {
      try {
        const res = await getLocations({
          level: "commune",
          province_code: location.province_code,
          district_code: code,
        });
        setCommunes(res.items);
      } catch {
        // Ignore
      }
    }
    if (roadmap) {
      runNavigate(query || roadmap.title_en, roadmap.service_id, nextLoc);
    }
  };

  const handleCommuneChange = async (code: string) => {
    const match = communes.find((c) => c.code === code);
    const nextLoc: LocationSelection = {
      province_code: location.province_code,
      province_kh: location.province_kh,
      province_en: location.province_en,
      district_code: location.district_code,
      district_kh: location.district_kh,
      district_en: location.district_en,
      ...(match
        ? {
            commune_code: match.code,
            commune_kh: match.name_kh,
            commune_en: match.name_en,
          }
        : {}),
    };
    setLocation(nextLoc);
    setVillages([]);
    if (code) {
      try {
        const res = await getLocations({
          level: "village",
          province_code: location.province_code,
          district_code: location.district_code,
          commune_code: code,
        });
        setVillages(res.items);
      } catch {
        // Ignore
      }
    }
    if (roadmap) {
      runNavigate(query || roadmap.title_en, roadmap.service_id, nextLoc);
    }
  };

  const handleVillageChange = (code: string) => {
    const match = villages.find((v) => v.code === code);
    const nextLoc: LocationSelection = {
      ...location,
      ...(match
        ? {
            village_code: match.code,
            village_kh: match.name_kh,
            village_en: match.name_en,
          }
        : {
            village_code: undefined,
            village_kh: undefined,
            village_en: undefined,
          }),
    };
    setLocation(nextLoc);
    if (roadmap) {
      runNavigate(query || roadmap.title_en, roadmap.service_id, nextLoc);
    }
  };

  const handleToggleChecklistItem = async (docId: string) => {
    const next = checkedIds.includes(docId)
      ? checkedIds.filter((id) => id !== docId)
      : [...checkedIds, docId];
    setCheckedIds(next);
    if (savedChecklist) {
      try {
        const updated = await updateChecklist(savedChecklist.id, {
          checked_item_ids: next,
          language,
        });
        setSavedChecklist(updated);
      } catch {
        // Keep optimistic UI state
      }
    }
  };

  const handleSaveChecklist = async () => {
    if (!roadmap) return;
    setSavingChecklist(true);
    try {
      const locSummary = [
        location.village_en,
        location.commune_en,
        location.district_en,
        location.province_en,
      ]
        .filter(Boolean)
        .join(", ");

      if (savedChecklist) {
        const updated = await updateChecklist(savedChecklist.id, {
          checked_item_ids: checkedIds,
          language,
        });
        setSavedChecklist(updated);
      } else {
        const created = await createChecklist({
          service_id: roadmap.service_id,
          service_title_kh: roadmap.title_kh,
          service_title_en: roadmap.title_en,
          language,
          location_summary: locSummary,
          items: roadmap.required_documents,
          checked_item_ids: checkedIds,
        });
        setSavedChecklist(created);
      }
    } catch (err) {
      setErrorMsg(
        err instanceof Error ? err.message : "Failed to save checklist."
      );
    } finally {
      setSavingChecklist(false);
    }
  };

  const checklistProgress = useMemo(() => {
    if (!roadmap || roadmap.required_documents.length === 0) return 0;
    return Math.round(
      (checkedIds.length / roadmap.required_documents.length) * 100
    );
  }, [roadmap, checkedIds]);

  const renderBi = (kh: string, en: string) => {
    if (sideBySide) {
      return (
        <span className="flex flex-col gap-0.5">
          <span className="khmer-text text-[#0F172A]">{kh}</span>
          <span className="text-[0.88em] font-normal text-[#475569]">{en}</span>
        </span>
      );
    }
    return language === "kh" ? kh : en;
  };

  return (
    <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
      {/* LEFT COLUMN: Prompt + 5 Quick Services + DataEF Cascading Location */}
      <div className="no-print space-y-5 lg:col-span-5">
        {/* Natural Language Service Prompt Card */}
        <section className="civic-card p-5">
          <div className="mb-3 flex items-center gap-2">
            <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-[#1B4D89]/10 text-[#1B4D89]">
              <Sparkles className="h-4 w-4" />
            </div>
            <h2 className="text-base font-bold text-[#0F172A]">
              {pickText(
                language,
                UI_TEXT.navigator.promptHeading.kh,
                UI_TEXT.navigator.promptHeading.en
              )}
            </h2>
          </div>

          <form
            onSubmit={(e) => {
              e.preventDefault();
              runNavigate(query);
            }}
            className="space-y-3"
          >
            <textarea
              rows={3}
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder={pickText(
                language,
                UI_TEXT.navigator.promptPlaceholder.kh,
                UI_TEXT.navigator.promptPlaceholder.en
              )}
              className="w-full rounded-lg border border-slate-300 bg-white px-3.5 py-2.5 text-sm text-[#0F172A] placeholder:text-slate-400 focus:border-[#1B4D89] focus:outline-none focus:ring-2 focus:ring-[#1B4D89]/20"
            />
            <button
              type="submit"
              disabled={loadingRoadmap}
              className="inline-flex min-h-[44px] w-full items-center justify-center gap-2 rounded-lg bg-[#1B4D89] px-4 py-2.5 text-sm font-semibold text-white shadow-sm transition hover:bg-[#1D4ED8] disabled:opacity-60"
            >
              {loadingRoadmap ? (
                <>
                  <Loader2 className="h-4 w-4 animate-spin" />
                  <span>
                    {pickText(
                      language,
                      UI_TEXT.navigator.generatingBtn.kh,
                      UI_TEXT.navigator.generatingBtn.en
                    )}
                  </span>
                </>
              ) : (
                <>
                  <Search className="h-4 w-4" />
                  <span>
                    {pickText(
                      language,
                      UI_TEXT.navigator.findGuidanceBtn.kh,
                      UI_TEXT.navigator.findGuidanceBtn.en
                    )}
                  </span>
                </>
              )}
            </button>
          </form>
        </section>

        {/* 5 Official Quick-Select Public Services */}
        <section className="civic-card p-5">
          <h3 className="mb-3 text-sm font-bold uppercase tracking-wide text-[#0A2540]">
            {pickText(
              language,
              UI_TEXT.navigator.quickServicesHeading.kh,
              UI_TEXT.navigator.quickServicesHeading.en
            )}
          </h3>
          <div className="space-y-2.5">
            {quickServices.map((svc) => {
              const active = selectedServiceId === svc.service_id;
              return (
                <button
                  key={svc.service_id}
                  type="button"
                  onClick={() => {
                    setSelectedServiceId(svc.service_id);
                    const qText =
                      language === "kh" ? svc.title_kh : svc.title_en;
                    setQuery(qText);
                    runNavigate(qText, svc.service_id);
                  }}
                  className={`flex min-h-[56px] w-full flex-col gap-1 rounded-xl border p-3.5 text-left transition-all ${
                    active
                      ? "border-[#1B4D89] bg-[#EFF6FF] ring-1 ring-[#1B4D89]"
                      : "border-[#E2E8F0] bg-white hover:border-[#1B4D89]/50 hover:bg-slate-50"
                  }`}
                >
                  <div className="flex w-full items-start justify-between gap-2">
                    <span className="text-sm font-semibold text-[#0F172A]">
                      {pickText(language, svc.title_kh, svc.title_en)}
                    </span>
                    <span className="shrink-0 rounded-md bg-[#0A2540] px-2 py-0.5 text-[10px] font-bold text-[#FDE68A]">
                      {svc.ministry_code}
                    </span>
                  </div>
                  <div className="flex flex-wrap items-center gap-3 text-xs text-[#475569] tabular-nums">
                    <span className="font-medium text-[#15803D]">
                      {svc.official_fee_khr === 0
                        ? pickText(language, "ឥតគិតថ្លៃ (0 ៛)", "Free (0 ៛)")
                        : `${formatKhr(svc.official_fee_khr)} (${formatUsd(
                            svc.official_fee_usd
                          )})`}
                    </span>
                    <span>•</span>
                    <span>
                      {pickText(
                        language,
                        svc.processing_time_kh,
                        svc.processing_time_en
                      )}
                    </span>
                    {svc.camdx_integrated && (
                      <span className="rounded bg-[#DCFCE7] px-1.5 py-0.5 text-[10px] font-semibold text-[#15803D]">
                        CamDX
                      </span>
                    )}
                  </div>
                </button>
              );
            })}
          </div>
        </section>

        {/* Cascading DataEF Location Selector */}
        <section className="civic-card p-5">
          <div className="mb-2 flex items-center justify-between gap-2">
            <div className="flex items-center gap-2">
              <MapPin className="h-4 w-4 text-[#C59B27]" />
              <h3 className="text-sm font-bold text-[#0A2540]">
                {pickText(
                  language,
                  UI_TEXT.navigator.locationHeading.kh,
                  UI_TEXT.navigator.locationHeading.en
                )}
              </h3>
            </div>
          </div>
          <p className="mb-3.5 text-xs text-[#475569]">
            {pickText(
              language,
              UI_TEXT.navigator.locationHint.kh,
              UI_TEXT.navigator.locationHint.en
            )}
          </p>

          <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
            <div>
              <label className="mb-1 block text-xs font-semibold text-[#0F172A]">
                {pickText(
                  language,
                  UI_TEXT.navigator.province.kh,
                  UI_TEXT.navigator.province.en
                )}
              </label>
              <select
                value={location.province_code || ""}
                onChange={(e) => handleProvinceChange(e.target.value)}
                className="min-h-[44px] w-full rounded-lg border border-slate-300 bg-white px-3 text-sm text-[#0F172A] focus:border-[#1B4D89] focus:outline-none"
              >
                <option value="">
                  {pickText(
                    language,
                    UI_TEXT.navigator.selectPlaceholder.kh,
                    UI_TEXT.navigator.selectPlaceholder.en
                  )}
                </option>
                {provinces.map((p) => (
                  <option key={p.code} value={p.code}>
                    {pickText(language, p.name_kh, p.name_en)}
                  </option>
                ))}
              </select>
            </div>

            <div>
              <label className="mb-1 block text-xs font-semibold text-[#0F172A]">
                {pickText(
                  language,
                  UI_TEXT.navigator.district.kh,
                  UI_TEXT.navigator.district.en
                )}
              </label>
              <select
                value={location.district_code || ""}
                disabled={!location.province_code}
                onChange={(e) => handleDistrictChange(e.target.value)}
                className="min-h-[44px] w-full rounded-lg border border-slate-300 bg-white px-3 text-sm text-[#0F172A] disabled:bg-slate-100 disabled:text-slate-400 focus:border-[#1B4D89] focus:outline-none"
              >
                <option value="">
                  {pickText(
                    language,
                    UI_TEXT.navigator.selectPlaceholder.kh,
                    UI_TEXT.navigator.selectPlaceholder.en
                  )}
                </option>
                {districts.map((d) => (
                  <option key={d.code} value={d.code}>
                    {pickText(language, d.name_kh, d.name_en)}
                  </option>
                ))}
              </select>
            </div>

            <div>
              <label className="mb-1 block text-xs font-semibold text-[#0F172A]">
                {pickText(
                  language,
                  UI_TEXT.navigator.commune.kh,
                  UI_TEXT.navigator.commune.en
                )}
              </label>
              <select
                value={location.commune_code || ""}
                disabled={!location.district_code}
                onChange={(e) => handleCommuneChange(e.target.value)}
                className="min-h-[44px] w-full rounded-lg border border-slate-300 bg-white px-3 text-sm text-[#0F172A] disabled:bg-slate-100 disabled:text-slate-400 focus:border-[#1B4D89] focus:outline-none"
              >
                <option value="">
                  {pickText(
                    language,
                    UI_TEXT.navigator.selectPlaceholder.kh,
                    UI_TEXT.navigator.selectPlaceholder.en
                  )}
                </option>
                {communes.map((c) => (
                  <option key={c.code} value={c.code}>
                    {pickText(language, c.name_kh, c.name_en)}
                  </option>
                ))}
              </select>
            </div>

            <div>
              <label className="mb-1 block text-xs font-semibold text-[#0F172A]">
                {pickText(
                  language,
                  UI_TEXT.navigator.village.kh,
                  UI_TEXT.navigator.village.en
                )}
              </label>
              <select
                value={location.village_code || ""}
                disabled={!location.commune_code}
                onChange={(e) => handleVillageChange(e.target.value)}
                className="min-h-[44px] w-full rounded-lg border border-slate-300 bg-white px-3 text-sm text-[#0F172A] disabled:bg-slate-100 disabled:text-slate-400 focus:border-[#1B4D89] focus:outline-none"
              >
                <option value="">
                  {pickText(
                    language,
                    UI_TEXT.navigator.selectPlaceholder.kh,
                    UI_TEXT.navigator.selectPlaceholder.en
                  )}
                </option>
                {villages.map((v) => (
                  <option key={v.code} value={v.code}>
                    {pickText(language, v.name_kh, v.name_en)}
                  </option>
                ))}
              </select>
            </div>
          </div>

          {locationSource && (
            <p className="mt-2.5 text-[11px] text-[#475569]">
              DataEF Dataset <code className="font-mono">pd_66a8603a00604c000123e147</code> •{" "}
              {locationSource}
            </p>
          )}
        </section>
      </div>

      {/* RIGHT COLUMN: Interactive Bilingual Service Roadmap Card */}
      <div className="space-y-5 lg:col-span-7">
        {errorMsg && (
          <div className="rounded-xl border border-[#B91C1C]/30 bg-[#FEE2E2] p-4 text-sm text-[#B91C1C]">
            {errorMsg}
          </div>
        )}

        {!roadmap && loadingRoadmap && (
          <div className="civic-card flex min-h-[360px] items-center justify-center p-8">
            <div className="flex flex-col items-center gap-3 text-[#475569]">
              <Loader2 className="h-8 w-8 animate-spin text-[#1B4D89]" />
              <p className="text-sm font-medium">
                {pickText(
                  language,
                  UI_TEXT.navigator.generatingBtn.kh,
                  UI_TEXT.navigator.generatingBtn.en
                )}
              </p>
            </div>
          </div>
        )}

        {roadmap && (
          <div className="space-y-5">
            {/* Top Roadmap Header Card */}
            <section className="civic-card overflow-hidden">
              <div className="border-b border-[#E2E8F0] bg-[#0A2540] px-5 py-4 text-white">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <div className="flex flex-wrap items-center gap-2">
                    <span className="inline-flex items-center gap-1.5 rounded-md bg-[#C59B27] px-2.5 py-1 text-xs font-bold text-[#0A2540]">
                      <Building2 className="h-3.5 w-3.5" />
                      {roadmap.ministry_code}
                    </span>
                    {roadmap.camdx_integrated && (
                      <span className="inline-flex items-center gap-1 rounded-md bg-[#DCFCE7] px-2.5 py-1 text-xs font-semibold text-[#15803D]">
                        <CheckCircle2 className="h-3.5 w-3.5" />
                        CamDX Integrated
                      </span>
                    )}
                    <span className="rounded-md bg-white/10 px-2 py-0.5 text-[11px] font-medium text-slate-200">
                      {roadmap.source_mode === "gemini"
                        ? "Gemini 2.5 Flash AI"
                        : pickText(
                            language,
                            "ទិន្នន័យផ្លូវការយោង",
                            "Verified Reference Data"
                          )}
                    </span>
                  </div>

                  {/* Side-by-Side (KH + EN) Toggle */}
                  <button
                    type="button"
                    onClick={() => setSideBySide((s) => !s)}
                    className={`no-print inline-flex min-h-[38px] items-center gap-1.5 rounded-lg border px-3 py-1.5 text-xs font-semibold transition ${
                      sideBySide
                        ? "border-[#C59B27] bg-[#C59B27] text-[#0A2540]"
                        : "border-white/25 bg-white/10 text-white hover:bg-white/20"
                    }`}
                  >
                    <Languages className="h-3.5 w-3.5" />
                    <span>{UI_TEXT.sideBySideLabel.kh}</span>
                  </button>
                </div>

                <h2 className="mt-3 text-lg font-bold leading-relaxed sm:text-xl">
                  {sideBySide ? (
                    <span className="flex flex-col gap-1">
                      <span className="khmer-text">{roadmap.title_kh}</span>
                      <span className="font-heading-en text-base font-medium text-slate-200">
                        {roadmap.title_en}
                      </span>
                    </span>
                  ) : (
                    pickText(language, roadmap.title_kh, roadmap.title_en)
                  )}
                </h2>
                <p className="mt-1 text-xs text-slate-300 sm:text-sm">
                  {sideBySide
                    ? `${roadmap.subtitle_kh} — ${roadmap.subtitle_en}`
                    : pickText(language, roadmap.subtitle_kh, roadmap.subtitle_en)}
                </p>
              </div>

              {/* Key Metrics Row: Fee, Time, Portal */}
              <div className="grid grid-cols-1 divide-y divide-[#E2E8F0] sm:grid-cols-3 sm:divide-x sm:divide-y-0">
                <div className="p-4">
                  <div className="flex items-center gap-1.5 text-xs font-semibold text-[#475569]">
                    <Coins className="h-4 w-4 text-[#C59B27]" />
                    <span>
                      {pickText(
                        language,
                        UI_TEXT.navigator.officialFee.kh,
                        UI_TEXT.navigator.officialFee.en
                      )}
                    </span>
                  </div>
                  <div className="mt-1 text-lg font-bold text-[#0F172A] tabular-nums">
                    {roadmap.official_fee_khr === 0
                      ? pickText(language, "ឥតគិតថ្លៃ (០ ៛)", "Free (0 ៛)")
                      : formatKhr(roadmap.official_fee_khr)}
                  </div>
                  <div className="text-xs font-medium text-[#15803D] tabular-nums">
                    ≈ {formatUsd(roadmap.official_fee_usd)} (@{" "}
                    {roadmap.exchange_rate_used.toLocaleString("en-US")} KHR)
                  </div>
                </div>

                <div className="p-4">
                  <div className="flex items-center gap-1.5 text-xs font-semibold text-[#475569]">
                    <Clock className="h-4 w-4 text-[#1B4D89]" />
                    <span>
                      {pickText(
                        language,
                        UI_TEXT.navigator.processingTime.kh,
                        UI_TEXT.navigator.processingTime.en
                      )}
                    </span>
                  </div>
                  <div className="mt-1 text-sm font-bold text-[#0F172A]">
                    {renderBi(
                      roadmap.processing_time_kh,
                      roadmap.processing_time_en
                    )}
                  </div>
                </div>

                <div className="p-4">
                  <div className="flex items-center gap-1.5 text-xs font-semibold text-[#475569]">
                    <Globe className="h-4 w-4 text-[#1B4D89]" />
                    <span>
                      {pickText(
                        language,
                        UI_TEXT.navigator.portalLabel.kh,
                        UI_TEXT.navigator.portalLabel.en
                      )}
                    </span>
                  </div>
                  <a
                    href={roadmap.portal_url}
                    target="_blank"
                    rel="noreferrer"
                    className="mt-1 inline-flex items-center gap-1 text-sm font-bold text-[#1B4D89] hover:underline"
                  >
                    <span>
                      {pickText(
                        language,
                        roadmap.portal_name_kh,
                        roadmap.portal_name_en
                      )}
                    </span>
                    <ExternalLink className="h-3.5 w-3.5 shrink-0" />
                  </a>
                </div>
              </div>

              <div className="border-t border-[#E2E8F0] bg-slate-50/70 px-5 py-3 text-xs text-[#475569]">
                <strong>
                  {pickText(language, "ក្រសួងទទួលបន្ទុក៖ ", "Ministry: ")}
                </strong>
                {renderBi(
                  roadmap.responsible_ministry_kh,
                  roadmap.responsible_ministry_en
                )}
                <div className="mt-1">
                  <strong>
                    {pickText(language, "សម្គាល់កម្រៃ៖ ", "Fee Notes: ")}
                  </strong>
                  {renderBi(roadmap.fee_notes_kh, roadmap.fee_notes_en)}
                </div>
              </div>
            </section>

            {/* Local OWSO Guidance Banner (when location is selected) */}
            {roadmap.owso_guidance && (
              <section className="rounded-xl border border-[#C59B27]/50 bg-[#FEF3C7]/60 p-4 shadow-xs">
                <div className="flex items-start gap-3">
                  <div className="mt-0.5 flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-[#C59B27] text-[#0A2540]">
                    <MapPin className="h-5 w-5" />
                  </div>
                  <div className="space-y-1 text-sm">
                    <div className="text-xs font-bold uppercase tracking-wide text-[#B45309]">
                      {pickText(
                        language,
                        UI_TEXT.navigator.owsoCardTitle.kh,
                        UI_TEXT.navigator.owsoCardTitle.en
                      )}
                    </div>
                    <h4 className="font-bold text-[#0F172A]">
                      {renderBi(
                        roadmap.owso_guidance.office_name_kh,
                        roadmap.owso_guidance.office_name_en
                      )}
                    </h4>
                    <p className="text-xs text-[#475569]">
                      {renderBi(
                        roadmap.owso_guidance.location_label_kh,
                        roadmap.owso_guidance.location_label_en
                      )}{" "}
                      •{" "}
                      {renderBi(
                        roadmap.owso_guidance.service_hours_kh,
                        roadmap.owso_guidance.service_hours_en
                      )}
                    </p>
                    <p className="pt-1 text-xs leading-relaxed text-[#0F172A]">
                      {renderBi(
                        roadmap.owso_guidance.advice_kh,
                        roadmap.owso_guidance.advice_en
                      )}
                    </p>
                  </div>
                </div>
              </section>
            )}

            {/* Interactive Document Checklist with Progress Bar + Print/Save */}
            <section className="civic-card p-5">
              <div className="mb-3 flex flex-wrap items-center justify-between gap-3">
                <div>
                  <h3 className="flex items-center gap-2 text-base font-bold text-[#0A2540]">
                    <FileText className="h-4 w-4 text-[#1B4D89]" />
                    <span>
                      {pickText(
                        language,
                        UI_TEXT.navigator.checklistTitle.kh,
                        UI_TEXT.navigator.checklistTitle.en
                      )}
                    </span>
                  </h3>
                  <p className="text-xs text-[#475569] tabular-nums">
                    {checkedIds.length} / {roadmap.required_documents.length}{" "}
                    {pickText(language, "ឯកសារបានត្រៀមរួច", "documents ready")} (
                    {checklistProgress}%)
                  </p>
                </div>

                <div className="no-print flex flex-wrap items-center gap-2">
                  <button
                    type="button"
                    onClick={handleSaveChecklist}
                    disabled={savingChecklist}
                    className="inline-flex min-h-[40px] items-center gap-1.5 rounded-lg border border-[#1B4D89] bg-white px-3 py-1.5 text-xs font-semibold text-[#1B4D89] transition hover:bg-[#EFF6FF]"
                  >
                    {savingChecklist ? (
                      <Loader2 className="h-3.5 w-3.5 animate-spin" />
                    ) : (
                      <Save className="h-3.5 w-3.5" />
                    )}
                    <span>
                      {savedChecklist
                        ? pickText(
                            language,
                            UI_TEXT.navigator.savedBadge.kh,
                            UI_TEXT.navigator.savedBadge.en
                          )
                        : pickText(
                            language,
                            UI_TEXT.navigator.saveChecklist.kh,
                            UI_TEXT.navigator.saveChecklist.en
                          )}
                    </span>
                  </button>

                  <button
                    type="button"
                    onClick={() => window.print()}
                    className="inline-flex min-h-[40px] items-center gap-1.5 rounded-lg bg-[#0A2540] px-3 py-1.5 text-xs font-semibold text-white transition hover:bg-[#0F294A]"
                  >
                    <Printer className="h-3.5 w-3.5" />
                    <span>
                      {pickText(
                        language,
                        UI_TEXT.navigator.printPdf.kh,
                        UI_TEXT.navigator.printPdf.en
                      )}
                    </span>
                  </button>
                </div>
              </div>

              {/* Progress Bar */}
              <div className="mb-4 h-2.5 w-full overflow-hidden rounded-full bg-slate-200">
                <div
                  className="h-full rounded-full bg-[#15803D] transition-all duration-300"
                  style={{ width: `${checklistProgress}%` }}
                />
              </div>

              <div className="space-y-2.5">
                {roadmap.required_documents.map((doc) => {
                  const checked = checkedIds.includes(doc.id);
                  return (
                    <label
                      key={doc.id}
                      className={`flex min-h-[52px] cursor-pointer items-start gap-3 rounded-xl border p-3.5 transition ${
                        checked
                          ? "border-[#15803D]/40 bg-[#DCFCE7]/40"
                          : "border-[#E2E8F0] bg-white hover:bg-slate-50"
                      }`}
                    >
                      <input
                        type="checkbox"
                        checked={checked}
                        onChange={() => handleToggleChecklistItem(doc.id)}
                        className="mt-1 h-5 w-5 shrink-0 accent-[#15803D]"
                      />
                      <div className="flex-1 space-y-1">
                        <div className="flex flex-wrap items-center justify-between gap-2">
                          <span
                            className={`text-sm font-semibold ${
                              checked
                                ? "text-[#15803D] line-through"
                                : "text-[#0F172A]"
                            }`}
                          >
                            {renderBi(doc.name_kh, doc.name_en)}
                          </span>
                          <div className="flex items-center gap-1.5">
                            <span
                              className={`rounded px-2 py-0.5 text-[10px] font-semibold ${
                                doc.is_mandatory
                                  ? "bg-[#FEE2E2] text-[#B91C1C]"
                                  : "bg-slate-100 text-[#475569]"
                              }`}
                            >
                              {doc.is_mandatory
                                ? pickText(
                                    language,
                                    UI_TEXT.navigator.mandatory.kh,
                                    UI_TEXT.navigator.mandatory.en
                                  )
                                : pickText(
                                    language,
                                    UI_TEXT.navigator.optional.kh,
                                    UI_TEXT.navigator.optional.en
                                  )}
                            </span>
                            {doc.original_required && (
                              <span className="rounded bg-[#FEF3C7] px-2 py-0.5 text-[10px] font-semibold text-[#B45309]">
                                {pickText(
                                  language,
                                  UI_TEXT.navigator.originalReq.kh,
                                  UI_TEXT.navigator.originalReq.en
                                )}
                              </span>
                            )}
                          </div>
                        </div>
                        <p className="text-xs text-[#475569]">
                          {renderBi(doc.description_kh, doc.description_en)}
                        </p>
                      </div>
                    </label>
                  );
                })}
              </div>

              {savedChecklist && (
                <div className="mt-3 rounded-lg bg-[#DCFCE7] px-3 py-2 text-xs font-medium text-[#15803D]">
                  {pickText(
                    language,
                    `បានរក្សាទុកបញ្ជីឯកសារក្នុងមូលដ្ឋានទិន្នន័យ (លេខកូដ៖ ${savedChecklist.id})`,
                    `Checklist saved to database (ID: ${savedChecklist.id})`
                  )}
                </div>
              )}

              {onSelectServiceForPrecheck && (
                <div className="no-print mt-4 flex justify-end">
                  <button
                    type="button"
                    onClick={() => onSelectServiceForPrecheck(roadmap.service_id)}
                    className="inline-flex min-h-[42px] items-center gap-2 rounded-lg bg-[#1B4D89]/10 px-4 py-2 text-xs font-bold text-[#1B4D89] transition hover:bg-[#1B4D89]/20"
                  >
                    <span>
                      {pickText(
                        language,
                        "បន្តទៅពិនិត្យរូបភាពឯកសារដោយ AI →",
                        "Verify Your Documents with AI Pre-Check →"
                      )}
                    </span>
                  </button>
                </div>
              )}
            </section>

            {/* Step-by-Step Procedure */}
            <section className="civic-card p-5">
              <h3 className="mb-4 text-base font-bold text-[#0A2540]">
                {pickText(
                  language,
                  UI_TEXT.navigator.stepsTitle.kh,
                  UI_TEXT.navigator.stepsTitle.en
                )}
              </h3>
              <ol className="space-y-3.5">
                {roadmap.steps.map((step) => {
                  const channelStyle =
                    step.channel === "online"
                      ? "bg-[#DCFCE7] text-[#15803D]"
                      : step.channel === "in_person"
                        ? "bg-[#FEF3C7] text-[#B45309]"
                        : "bg-[#EFF6FF] text-[#1B4D89]";
                  const channelText =
                    step.channel === "online"
                      ? pickText(
                          language,
                          UI_TEXT.navigator.onlineChannel.kh,
                          UI_TEXT.navigator.onlineChannel.en
                        )
                      : step.channel === "in_person"
                        ? pickText(
                            language,
                            UI_TEXT.navigator.inPersonChannel.kh,
                            UI_TEXT.navigator.inPersonChannel.en
                          )
                        : pickText(
                            language,
                            UI_TEXT.navigator.hybridChannel.kh,
                            UI_TEXT.navigator.hybridChannel.en
                          );

                  return (
                    <li
                      key={step.step_number}
                      className="flex gap-3.5 rounded-xl border border-[#E2E8F0] p-4"
                    >
                      <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-full bg-[#0A2540] text-xs font-bold text-white tabular-nums">
                        {step.step_number}
                      </div>
                      <div className="flex-1 space-y-1">
                        <div className="flex flex-wrap items-center justify-between gap-2">
                          <h4 className="text-sm font-bold text-[#0F172A]">
                            {renderBi(step.title_kh, step.title_en)}
                          </h4>
                          <span
                            className={`rounded-full px-2.5 py-0.5 text-[11px] font-semibold ${channelStyle}`}
                          >
                            {channelText}
                          </span>
                        </div>
                        <p className="text-xs leading-relaxed text-[#475569]">
                          {renderBi(step.description_kh, step.description_en)}
                        </p>
                        <div className="flex flex-wrap items-center gap-3 pt-1 text-[11px] font-medium text-[#1B4D89]">
                          <span>
                            {renderBi(
                              step.portal_or_office_kh,
                              step.portal_or_office_en
                            )}
                          </span>
                          <span>•</span>
                          <span className="text-[#475569]">
                            {renderBi(
                              step.estimated_duration_kh,
                              step.estimated_duration_en
                            )}
                          </span>
                        </div>
                      </div>
                    </li>
                  );
                })}
              </ol>
            </section>

            {/* Rejection-Prevention Tips + CamDX X-Road Metadata */}
            <div className="grid grid-cols-1 gap-5 md:grid-cols-2">
              <section className="civic-card p-5">
                <h3 className="mb-3 flex items-center gap-2 text-sm font-bold text-[#B45309]">
                  <AlertTriangle className="h-4 w-4 shrink-0" />
                  <span>
                    {pickText(
                      language,
                      UI_TEXT.navigator.tipsTitle.kh,
                      UI_TEXT.navigator.tipsTitle.en
                    )}
                  </span>
                </h3>
                <ul className="space-y-2.5">
                  {roadmap.rejection_prevention_tips.map((tip, idx) => (
                    <li
                      key={idx}
                      className="rounded-lg border border-[#FEF3C7] bg-[#FEF3C7]/40 p-3 text-xs"
                    >
                      <div className="font-bold text-[#0F172A]">
                        {renderBi(tip.title_kh, tip.title_en)}
                      </div>
                      <p className="mt-1 text-[#475569]">
                        {renderBi(tip.detail_kh, tip.detail_en)}
                      </p>
                    </li>
                  ))}
                </ul>
              </section>

              <section className="civic-card p-5">
                <h3 className="mb-3 text-sm font-bold text-[#0A2540]">
                  {pickText(
                    language,
                    UI_TEXT.navigator.camdxSchemaTitle.kh,
                    UI_TEXT.navigator.camdxSchemaTitle.en
                  )}
                </h3>
                <dl className="space-y-2 text-xs">
                  <div className="rounded-lg bg-slate-50 p-2.5">
                    <dt className="font-semibold text-[#475569]">
                      X-Road Service Code
                    </dt>
                    <dd className="mt-0.5 break-all font-mono text-[11px] text-[#0A2540]">
                      {roadmap.camdx_metadata.xroad_service_code}
                    </dd>
                  </div>
                  <div className="rounded-lg bg-slate-50 p-2.5">
                    <dt className="font-semibold text-[#475569]">
                      {pickText(language, "ស្ថាប័នតភ្ជាប់", "Integrated Agencies")}
                    </dt>
                    <dd className="mt-1 flex flex-wrap gap-1.5">
                      {roadmap.camdx_metadata.integrated_agencies.map((ag) => (
                        <span
                          key={ag}
                          className="rounded border border-[#E2E8F0] bg-white px-2 py-0.5 font-semibold text-[#1B4D89]"
                        >
                          {ag}
                        </span>
                      ))}
                    </dd>
                  </div>
                  <div className="text-[11px] text-[#475569]">
                    <strong>
                      {pickText(language, "មូលដ្ឋានគតិយុត្ត៖ ", "Legal Basis: ")}
                    </strong>
                    {renderBi(
                      roadmap.legal_reference_kh,
                      roadmap.legal_reference_en
                    )}
                  </div>
                </dl>
              </section>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
