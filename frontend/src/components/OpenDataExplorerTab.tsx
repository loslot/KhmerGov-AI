"use client";

import React, { useEffect, useState } from "react";
import {
  ChevronLeft,
  ChevronRight,
  Database,
  ExternalLink,
  Loader2,
  MapPin,
  Search,
} from "lucide-react";
import {
  DatasetsResponse,
  LanguageCode,
  LocationsResponse,
} from "@/types/civic";
import { UI_TEXT, pickText } from "@/lib/i18n";
import { getDatasets, getLocations } from "@/lib/api";

export function OpenDataExplorerTab({ language }: { language: LanguageCode }) {
  const [search, setSearch] = useState("");
  const [datasetsRes, setDatasetsRes] = useState<DatasetsResponse | null>(null);
  const [loadingDatasets, setLoadingDatasets] = useState(false);
  const [datasetError, setDatasetError] = useState(false);

  const [locFilter, setLocFilter] = useState("");
  const [locPage, setLocPage] = useState(1);
  const [locationsRes, setLocationsRes] = useState<LocationsResponse | null>(
    null
  );
  const [loadingLocations, setLoadingLocations] = useState(false);
  const [locationError, setLocationError] = useState(false);

  const loadDatasets = async (searchTerm: string) => {
    setLoadingDatasets(true);
    setDatasetError(false);
    try {
      const res = await getDatasets({
        search: searchTerm.trim() || undefined,
        page: 1,
        page_size: 9,
      });
      setDatasetsRes(res);
    } catch {
      setDatasetError(true);
    } finally {
      setLoadingDatasets(false);
    }
  };

  const loadDivisionRecords = async (pageNum: number, filterTerm: string) => {
    setLoadingLocations(true);
    setLocationError(false);
    try {
      const res = await getLocations({
        level: "raw",
        search: filterTerm.trim() || undefined,
        page: pageNum,
        page_size: 12,
      });
      setLocationsRes(res);
    } catch {
      setLocationError(true);
    } finally {
      setLoadingLocations(false);
    }
  };

  useEffect(() => {
    loadDatasets("");
    loadDivisionRecords(1, "");
  }, []);

  return (
    <div className="space-y-6">
      {/* Header Banner */}
      <section className="civic-card p-5">
        <div className="flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
          <div className="space-y-1">
            <h2 className="flex items-center gap-2 text-lg font-bold text-[#0A2540]">
              <Database className="h-5 w-5 text-[#1B4D89]" />
              <span>
                {pickText(
                  language,
                  UI_TEXT.opendata.heading.kh,
                  UI_TEXT.opendata.heading.en
                )}
              </span>
            </h2>
            <p className="text-xs text-[#475569]">
              {pickText(
                language,
                UI_TEXT.opendata.subheading.kh,
                UI_TEXT.opendata.subheading.en
              )}
            </p>
          </div>

          <form
            onSubmit={(e) => {
              e.preventDefault();
              loadDatasets(search);
            }}
            className="flex w-full gap-2 md:w-auto md:min-w-[380px]"
          >
            <input
              type="text"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder={pickText(
                language,
                UI_TEXT.opendata.searchPlaceholder.kh,
                UI_TEXT.opendata.searchPlaceholder.en
              )}
              className="min-h-[44px] flex-1 rounded-lg border border-slate-300 bg-white px-3.5 text-sm text-[#0F172A] focus:border-[#1B4D89] focus:outline-none"
            />
            <button
              type="submit"
              className="inline-flex min-h-[44px] items-center gap-1.5 rounded-lg bg-[#1B4D89] px-4 text-xs font-semibold text-white hover:bg-[#1D4ED8]"
            >
              <Search className="h-4 w-4" />
              <span>{pickText(language, "ស្វែងរក", "Search")}</span>
            </button>
          </form>
        </div>
      </section>

      {/* Public Datasets Catalog */}
      <section className="space-y-3">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <h3 className="text-base font-bold text-[#0A2540]">
            {pickText(
              language,
              UI_TEXT.opendata.datasetsTitle.kh,
              UI_TEXT.opendata.datasetsTitle.en
            )}
          </h3>
          {datasetsRes && (
            <div className="flex items-center gap-2 text-xs">
              <span className="font-semibold text-[#475569] tabular-nums">
                {datasetsRes.total.toLocaleString("en-US")}{" "}
                {pickText(language, "សំណុំទិន្នន័យ", "datasets")}
              </span>
              <span
                className={`rounded-full px-2.5 py-0.5 text-[11px] font-semibold ${
                  datasetsRes.is_live
                    ? "bg-[#DCFCE7] text-[#15803D]"
                    : "bg-[#FEF3C7] text-[#B45309]"
                }`}
              >
                {datasetsRes.source}
              </span>
            </div>
          )}
        </div>

        {loadingDatasets ? (
          <div className="civic-card flex min-h-[180px] items-center justify-center">
            <Loader2 className="h-6 w-6 animate-spin text-[#1B4D89]" />
          </div>
        ) : (
          datasetError ? (
            <div className="civic-card p-5 text-sm text-[#B91C1C]" role="alert">
              {pickText(language, "មិនអាចភ្ជាប់ទៅកាតាឡុក DataEF បានទេ។ សូមព្យាយាមម្តងទៀត។", "Could not load the DataEF catalog. Please try again.")}
            </div>
          ) : datasetsRes?.datasets.length === 0 ? (
            <div className="civic-card p-5 text-sm text-[#475569]">
              {pickText(language, "រកមិនឃើញសំណុំទិន្នន័យទេ។", "No datasets found.")}
            </div>
          ) : (
          <div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
            {datasetsRes?.datasets.map((ds) => (
              <article
                key={ds.id}
                className="civic-card flex flex-col justify-between p-4 transition hover:border-[#1B4D89]/50"
              >
                <div className="space-y-2">
                  <div className="flex items-center justify-between gap-2">
                    <span className="rounded bg-[#0A2540]/5 px-2 py-0.5 text-[11px] font-semibold text-[#1B4D89]">
                      {pickText(language, ds.category_kh, ds.category_en)}
                    </span>
                    <div className="flex gap-1">
                      {ds.formats.map((fmt) => (
                        <span
                          key={fmt}
                          className="rounded bg-[#FEF3C7] px-1.5 py-0.5 text-[10px] font-bold text-[#B45309]"
                        >
                          {fmt}
                        </span>
                      ))}
                    </div>
                  </div>
                  <h4 className="text-sm font-bold leading-snug text-[#0F172A]">
                    {pickText(language, ds.title_kh, ds.title_en)}
                  </h4>
                  <p className="line-clamp-3 text-xs leading-relaxed text-[#475569]">
                    {pickText(language, ds.description_kh, ds.description_en)}
                  </p>
                </div>

                <div className="mt-4 flex items-center justify-between border-t border-[#E2E8F0] pt-3 text-[11px] text-[#475569]">
                  <span className="truncate font-medium">
                    {pickText(language, ds.organization_kh, ds.organization_en)}
                  </span>
                  <a
                    href={ds.api_url}
                    target="_blank"
                    rel="noreferrer"
                    className="inline-flex shrink-0 items-center gap-1 font-semibold text-[#1B4D89] hover:underline"
                  >
                    <span>JSON API</span>
                    <ExternalLink className="h-3 w-3" />
                  </a>
                </div>
              </article>
            ))}
          </div>
          )
        )}
      </section>

      {/* Cambodia Administrative Divisions Dataset Viewer (pd_66a8603a00604c000123e147) */}
      <section className="civic-card overflow-hidden">
        <div className="flex flex-col gap-3 border-b border-[#E2E8F0] bg-slate-50/70 px-5 py-4 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h3 className="flex items-center gap-2 text-sm font-bold text-[#0A2540]">
              <MapPin className="h-4 w-4 text-[#C59B27]" />
              <span>
                {pickText(
                  language,
                  UI_TEXT.opendata.divisionsTitle.kh,
                  UI_TEXT.opendata.divisionsTitle.en
                )}
              </span>
            </h3>
            {locationsRes && (
              <p className="mt-0.5 text-xs text-[#475569] tabular-nums">
                {locationsRes.total.toLocaleString("en-US")}{" "}
                {pickText(language, "កំណត់ត្រាសរុប", "total records")} •{" "}
                {locationsRes.source}
              </p>
            )}
          </div>

          <form
            onSubmit={(e) => {
              e.preventDefault();
              setLocPage(1);
              loadDivisionRecords(1, locFilter);
            }}
            className="flex gap-2"
          >
            <input
              type="text"
              value={locFilter}
              onChange={(e) => setLocFilter(e.target.value)}
              placeholder={pickText(
                language,
                UI_TEXT.opendata.filterPlaceholder.kh,
                UI_TEXT.opendata.filterPlaceholder.en
              )}
              className="min-h-[40px] rounded-lg border border-slate-300 bg-white px-3 text-xs text-[#0F172A] focus:border-[#1B4D89] focus:outline-none"
            />
            <button
              type="submit"
              className="min-h-[40px] rounded-lg bg-[#0A2540] px-3 text-xs font-semibold text-white hover:bg-[#0F294A]"
            >
              {pickText(language, "ត្រង", "Filter")}
            </button>
          </form>
        </div>

        <div className="overflow-x-auto">
          {loadingLocations ? (
            <div className="flex min-h-[160px] items-center justify-center">
              <Loader2 className="h-6 w-6 animate-spin text-[#1B4D89]" />
            </div>
          ) : locationError ? (
            <p className="p-6 text-sm text-[#B91C1C]" role="alert">
              {pickText(language, "មិនអាចផ្ទុកទិន្នន័យទីតាំងបានទេ។ សូមព្យាយាមម្តងទៀត។", "Could not load location records. Please try again.")}
            </p>
          ) : (
            <table className="w-full text-left text-xs">
              <thead className="border-b border-[#E2E8F0] bg-slate-50 text-[11px] font-bold uppercase text-[#475569]">
                <tr>
                  <th className="px-4 py-3">{pickText(language, "រាជធានី-ខេត្ត", "Province")}</th>
                  <th className="px-4 py-3">{pickText(language, "ក្រុង-ស្រុក-ខណ្ឌ", "District")}</th>
                  <th className="px-4 py-3">{pickText(language, "ឃុំ-សង្កាត់", "Commune")}</th>
                  <th className="px-4 py-3">{pickText(language, "លេខកូដភូមិ", "Village Code")}</th>
                  <th className="px-4 py-3">
                    {pickText(language, "ឈ្មោះជាភាសាខ្មែរ", "Khmer Name")}
                  </th>
                  <th className="px-4 py-3">
                    {pickText(language, "ឈ្មោះជាភាសាអង់គ្លេស", "English Name")}
                  </th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[#E2E8F0]">
                {locationsRes?.raw_records.map((rec, idx) => (
                  <tr key={idx} className="hover:bg-slate-50/80">
                    <td className="px-4 py-2.5 font-mono text-[#475569]">
                      {String(rec.province_code ?? "")}
                    </td>
                    <td className="px-4 py-2.5 font-mono text-[#475569]">
                      {String(rec.district_code ?? "")}
                    </td>
                    <td className="px-4 py-2.5 font-mono text-[#475569]">
                      {String(rec.commune_code ?? "")}
                    </td>
                    <td className="px-4 py-2.5 font-mono font-semibold text-[#1B4D89]">
                      {String(rec.village_code ?? "")}
                    </td>
                    <td className="khmer-text px-4 py-2.5 font-medium text-[#0F172A]">
                      {String(rec.village_kh ?? "")}
                    </td>
                    <td className="px-4 py-2.5 text-[#0F172A]">
                      {String(rec.village_en ?? "")}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </div>

        {/* Pagination */}
        <div className="flex items-center justify-between border-t border-[#E2E8F0] px-5 py-3 text-xs">
          <span className="text-[#475569] tabular-nums">
            {pickText(language, "ទំព័រទី", "Page")} {locPage}
          </span>
          <div className="flex items-center gap-2">
            <button
              type="button"
              disabled={locPage <= 1 || loadingLocations}
              onClick={() => {
                const prev = Math.max(1, locPage - 1);
                setLocPage(prev);
                loadDivisionRecords(prev, locFilter);
              }}
              className="inline-flex min-h-[36px] items-center gap-1 rounded-lg border border-slate-300 bg-white px-3 font-semibold text-[#0F172A] disabled:opacity-40"
            >
              <ChevronLeft className="h-3.5 w-3.5" />
              <span>{pickText(language, "មុន", "Prev")}</span>
            </button>
            <button
              type="button"
              disabled={loadingLocations}
              onClick={() => {
                const next = locPage + 1;
                setLocPage(next);
                loadDivisionRecords(next, locFilter);
              }}
              className="inline-flex min-h-[36px] items-center gap-1 rounded-lg border border-slate-300 bg-white px-3 font-semibold text-[#0F172A] disabled:opacity-40"
            >
              <span>{pickText(language, "បន្ទាប់", "Next")}</span>
              <ChevronRight className="h-3.5 w-3.5" />
            </button>
          </div>
        </div>
      </section>
    </div>
  );
}
