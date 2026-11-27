"use client";

import React, { useEffect, useRef, useState } from "react";
import {
  AlertCircle,
  Camera,
  CheckCircle2,
  FileSearch,
  Languages,
  Loader2,
  ShieldAlert,
  UploadCloud,
  XCircle,
} from "lucide-react";
import {
  DocumentVerifyResponse,
  LanguageCode,
  QuickServiceSummary,
} from "@/types/civic";
import { UI_TEXT, pickText } from "@/lib/i18n";
import { getQuickServices, verifyDocument } from "@/lib/api";

interface DocumentPreCheckTabProps {
  language: LanguageCode;
  initialServiceId?: string;
}

export function DocumentPreCheckTab({
  language,
  initialServiceId,
}: DocumentPreCheckTabProps) {
  const [services, setServices] = useState<QuickServiceSummary[]>([]);
  const [serviceType, setServiceType] = useState<string>(
    initialServiceId || "camdx_sme_registration"
  );
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [previewUrl, setPreviewUrl] = useState<string | null>(null);
  const [isDragging, setIsDragging] = useState(false);
  const [loading, setLoading] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [result, setResult] = useState<DocumentVerifyResponse | null>(null);
  const [sideBySide, setSideBySide] = useState(false);

  const fileInputRef = useRef<HTMLInputElement>(null);
  const cameraInputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (initialServiceId) {
      setServiceType(initialServiceId);
    }
  }, [initialServiceId]);

  useEffect(() => {
    getQuickServices()
      .then(setServices)
      .catch(() => {
        // Fallback options if API unavailable initially
      });
  }, []);

  useEffect(() => {
    return () => {
      if (previewUrl) URL.revokeObjectURL(previewUrl);
    };
  }, [previewUrl]);

  const handleFileChosen = (file: File | null) => {
    if (!file) return;
    if (!file.type.startsWith("image/")) {
      setErrorMsg(pickText(language, "សូមជ្រើសរើសឯកសាររូបភាព។", "Choose an image file."));
      return;
    }
    if (file.size > 10 * 1024 * 1024) {
      setErrorMsg(pickText(language, "ទំហំរូបភាពត្រូវតិចជាង ១០ មេកាបៃ។", "Image must be smaller than 10 MB."));
      return;
    }
    setSelectedFile(file);
    setResult(null);
    setErrorMsg(null);
    if (previewUrl) URL.revokeObjectURL(previewUrl);
    setPreviewUrl(URL.createObjectURL(file));
  };

  const handleAnalyze = async () => {
    if (!selectedFile) return;
    setLoading(true);
    setErrorMsg(null);
    try {
      const res = await verifyDocument({
        file: selectedFile,
        service_type: serviceType,
        language,
      });
      setResult(res);
    } catch (err) {
      setErrorMsg(
        err instanceof Error ? err.message : "Document verification failed."
      );
    } finally {
      setLoading(false);
    }
  };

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

  const statusStyles = (status: DocumentVerifyResponse["status"]) => {
    if (status === "READY_TO_SUBMIT") {
      return {
        badge: "bg-[#DCFCE7] text-[#15803D] border-[#15803D]/30",
        bar: "bg-[#15803D]",
        icon: <CheckCircle2 className="h-5 w-5 text-[#15803D]" />,
      };
    }
    if (status === "NEEDS_ATTENTION") {
      return {
        badge: "bg-[#FEF3C7] text-[#B45309] border-[#B45309]/30",
        bar: "bg-[#D97706]",
        icon: <ShieldAlert className="h-5 w-5 text-[#B45309]" />,
      };
    }
    return {
      badge: "bg-[#FEE2E2] text-[#B91C1C] border-[#B91C1C]/30",
      bar: "bg-[#B91C1C]",
      icon: <XCircle className="h-5 w-5 text-[#B91C1C]" />,
    };
  };

  return (
    <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
      {/* LEFT COLUMN: Upload / Mobile Camera Capture */}
      <section className="civic-card p-5 lg:col-span-5">
        <div className="mb-4 space-y-1">
          <h2 className="text-base font-bold text-[#0A2540]">
            {pickText(
              language,
              UI_TEXT.precheck.heading.kh,
              UI_TEXT.precheck.heading.en
            )}
          </h2>
          <p className="text-xs leading-relaxed text-[#475569]">
            {pickText(
              language,
              UI_TEXT.precheck.subheading.kh,
              UI_TEXT.precheck.subheading.en
            )}
          </p>
        </div>

        <div className="space-y-4">
          <div>
            <label className="mb-1.5 block text-xs font-semibold text-[#0F172A]">
              {pickText(
                language,
                UI_TEXT.precheck.selectServiceLabel.kh,
                UI_TEXT.precheck.selectServiceLabel.en
              )}
            </label>
            <select
              value={serviceType}
              onChange={(e) => setServiceType(e.target.value)}
              className="min-h-[44px] w-full rounded-lg border border-slate-300 bg-white px-3 text-sm text-[#0F172A] focus:border-[#1B4D89] focus:outline-none"
            >
              {services.length > 0 ? (
                services.map((svc) => (
                  <option key={svc.service_id} value={svc.service_id}>
                    {pickText(language, svc.title_kh, svc.title_en)}
                  </option>
                ))
              ) : (
                <>
                  <option value="camdx_sme_registration">
                    {pickText(
                      language,
                      "ការចុះបញ្ជីអាជីវកម្ម CamDX",
                      "CamDX SME Business Registration"
                    )}
                  </option>
                  <option value="khmer_national_id">
                    {pickText(
                      language,
                      "អត្តសញ្ញាណប័ណ្ណសញ្ជាតិខ្មែរ",
                      "Khmer National ID Card"
                    )}
                  </option>
                  <option value="gdt_patent_tax">
                    {pickText(language, "ពន្ធប៉ាតង់ GDT", "GDT Patent Tax")}
                  </option>
                  <option value="nssf_registration">
                    {pickText(language, "ប.ស.ស. (NSSF)", "NSSF Registration")}
                  </option>
                  <option value="vehicle_transfer">
                    {pickText(
                      language,
                      "ផ្ទេរកម្មសិទ្ធិយានយន្ត",
                      "Vehicle Ownership Transfer"
                    )}
                  </option>
                </>
              )}
            </select>
          </div>

          {/* Dropzone */}
          <div
            onDragOver={(e) => {
              e.preventDefault();
              setIsDragging(true);
            }}
            onDragLeave={() => setIsDragging(false)}
            onDrop={(e) => {
              e.preventDefault();
              setIsDragging(false);
              const file = e.dataTransfer.files?.[0];
              if (file) handleFileChosen(file);
            }}
            onClick={() => fileInputRef.current?.click()}
            className={`flex min-h-[190px] cursor-pointer flex-col items-center justify-center rounded-xl border-2 border-dashed p-5 text-center transition ${
              isDragging
                ? "border-[#1B4D89] bg-[#EFF6FF]"
                : "border-slate-300 bg-slate-50/60 hover:border-[#1B4D89]/60 hover:bg-slate-50"
            }`}
          >
            {previewUrl ? (
              <div className="space-y-2.5">
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img
                  src={previewUrl}
                  alt="Uploaded document preview"
                  className="mx-auto max-h-44 rounded-lg border border-slate-200 object-contain shadow-xs"
                />
                <p className="text-xs font-medium text-[#0F172A]">
                  {selectedFile?.name} (
                  {Math.max(1, Math.round((selectedFile?.size || 0) / 1024))} KB)
                </p>
              </div>
            ) : (
              <div className="space-y-2">
                <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-full bg-[#1B4D89]/10 text-[#1B4D89]">
                  <UploadCloud className="h-6 w-6" />
                </div>
                <p className="text-sm font-semibold text-[#0F172A]">
                  {pickText(
                    language,
                    UI_TEXT.precheck.dropzoneTitle.kh,
                    UI_TEXT.precheck.dropzoneTitle.en
                  )}
                </p>
                <p className="text-xs text-[#475569]">
                  {pickText(
                    language,
                    UI_TEXT.precheck.dropzoneHint.kh,
                    UI_TEXT.precheck.dropzoneHint.en
                  )}
                </p>
              </div>
            )}
          </div>

          <input
            ref={fileInputRef}
            type="file"
            accept="image/*"
            className="hidden"
            onChange={(e) => handleFileChosen(e.target.files?.[0] || null)}
          />
          <input
            ref={cameraInputRef}
            type="file"
            accept="image/*"
            capture="environment"
            className="hidden"
            onChange={(e) => handleFileChosen(e.target.files?.[0] || null)}
          />

          <div className="grid grid-cols-2 gap-2.5">
            <button
              type="button"
              onClick={() => fileInputRef.current?.click()}
              className="inline-flex min-h-[44px] items-center justify-center gap-2 rounded-lg border border-slate-300 bg-white px-3 py-2 text-xs font-semibold text-[#0F172A] hover:bg-slate-50"
            >
              <UploadCloud className="h-4 w-4 text-[#1B4D89]" />
              <span>
                {pickText(
                  language,
                  UI_TEXT.precheck.chooseFileBtn.kh,
                  UI_TEXT.precheck.chooseFileBtn.en
                )}
              </span>
            </button>
            <button
              type="button"
              onClick={() => cameraInputRef.current?.click()}
              className="inline-flex min-h-[44px] items-center justify-center gap-2 rounded-lg border border-[#C59B27] bg-[#FEF3C7]/60 px-3 py-2 text-xs font-semibold text-[#0A2540] hover:bg-[#FEF3C7]"
            >
              <Camera className="h-4 w-4 text-[#B45309]" />
              <span>
                {pickText(
                  language,
                  UI_TEXT.precheck.takePhotoBtn.kh,
                  UI_TEXT.precheck.takePhotoBtn.en
                )}
              </span>
            </button>
          </div>

          <button
            type="button"
            disabled={!selectedFile || loading}
            onClick={handleAnalyze}
            className="inline-flex min-h-[46px] w-full items-center justify-center gap-2 rounded-lg bg-[#1B4D89] px-4 py-2.5 text-sm font-semibold text-white shadow-sm transition hover:bg-[#1D4ED8] disabled:cursor-not-allowed disabled:opacity-50"
          >
            {loading ? (
              <>
                <Loader2 className="h-4 w-4 animate-spin" />
                <span>
                  {pickText(
                    language,
                    UI_TEXT.precheck.analyzingBtn.kh,
                    UI_TEXT.precheck.analyzingBtn.en
                  )}
                </span>
              </>
            ) : (
              <>
                <FileSearch className="h-4 w-4" />
                <span>
                  {pickText(
                    language,
                    UI_TEXT.precheck.runCheckBtn.kh,
                    UI_TEXT.precheck.runCheckBtn.en
                  )}
                </span>
              </>
            )}
          </button>

          {errorMsg && (
            <div className="rounded-lg border border-[#B91C1C]/30 bg-[#FEE2E2] p-3 text-xs text-[#B91C1C]">
              {errorMsg}
            </div>
          )}
        </div>
      </section>

      {/* RIGHT COLUMN: Bilingual Verification Report Card */}
      <section className="lg:col-span-7">
        {!result ? (
          <div className="civic-card flex min-h-[420px] flex-col items-center justify-center p-8 text-center">
            <div className="mb-3 flex h-14 w-14 items-center justify-center rounded-2xl bg-[#0A2540]/5 text-[#1B4D89]">
              <FileSearch className="h-7 w-7" />
            </div>
            <h3 className="text-base font-bold text-[#0F172A]">
              {pickText(
                language,
                "រង់ចាំការផ្ទុកឯកសារដើម្បីវិភាគ",
                "Upload a Document Photo to Inspect Readiness"
              )}
            </h3>
            <p className="mt-1.5 max-w-md text-xs leading-relaxed text-[#475569]">
              {pickText(
                language,
                "ប្រព័ន្ធនឹងវាយតម្លៃពិន្ទុភាពត្រៀមរួចរាល់ (0–100%) ពិនិត្យត្រា ហត្ថលេខា ភាពច្បាស់នៃអក្សរខ្មែរ និងផ្តល់អនុសាសន៍កែលម្អជាពីរភាសា។",
                "KhmerGov Copilot evaluates readiness (0–100%), checks Khmer/Latin legibility, stamps, signatures, and gives actionable tips in both KH & EN."
              )}
            </p>
          </div>
        ) : (
          <div className="civic-card overflow-hidden">
            {/* Report Header */}
            <div className="border-b border-[#E2E8F0] bg-[#0A2540] px-5 py-4 text-white">
              <div className="flex flex-wrap items-center justify-between gap-3">
                <div className="flex items-center gap-2">
                  <span className="rounded-md bg-[#C59B27] px-2.5 py-0.5 text-xs font-bold text-[#0A2540]">
                    {result.source_mode === "gemini_vision"
                      ? "Gemini 2.5 Flash Vision"
                      : "Demo Pre-Check Mode"}
                  </span>
                  <span className="text-xs text-slate-300">
                    {renderBi(result.image_quality_kh, result.image_quality_en)}
                  </span>
                </div>

                {/* Side-by-Side (KH + EN) Toggle */}
                <button
                  type="button"
                  onClick={() => setSideBySide((s) => !s)}
                  className={`inline-flex min-h-[38px] items-center gap-1.5 rounded-lg border px-3 py-1.5 text-xs font-semibold transition ${
                    sideBySide
                      ? "border-[#C59B27] bg-[#C59B27] text-[#0A2540]"
                      : "border-white/25 bg-white/10 text-white hover:bg-white/20"
                  }`}
                >
                  <Languages className="h-3.5 w-3.5" />
                  <span>{UI_TEXT.sideBySideLabel.kh}</span>
                </button>
              </div>

              <h3 className="mt-3 text-lg font-bold">
                {sideBySide ? (
                  <span className="flex flex-col gap-0.5">
                    <span className="khmer-text">
                      {result.document_type_detected_kh}
                    </span>
                    <span className="text-sm font-medium text-slate-200">
                      {result.document_type_detected_en}
                    </span>
                  </span>
                ) : (
                  pickText(
                    language,
                    result.document_type_detected_kh,
                    result.document_type_detected_en
                  )
                )}
              </h3>
            </div>

            {/* Readiness Score & Semantic Status Banner */}
            <div className="border-b border-[#E2E8F0] p-5">
              <div className="flex flex-wrap items-center justify-between gap-4">
                <div>
                  <div className="text-xs font-semibold uppercase tracking-wide text-[#475569]">
                    {pickText(
                      language,
                      UI_TEXT.precheck.readinessScore.kh,
                      UI_TEXT.precheck.readinessScore.en
                    )}
                  </div>
                  <div className="mt-1 flex items-baseline gap-2">
                    <span className="text-3xl font-extrabold text-[#0A2540] tabular-nums">
                      {result.readiness_score}%
                    </span>
                  </div>
                </div>

                <div
                  className={`inline-flex items-center gap-2 rounded-full border px-4 py-2 text-xs font-bold ${
                    statusStyles(result.status).badge
                  }`}
                >
                  {statusStyles(result.status).icon}
                  <span>
                    {result.status_label_kh} / {result.status_label_en}
                  </span>
                </div>
              </div>

              <div className="mt-3 h-3 w-full overflow-hidden rounded-full bg-slate-200">
                <div
                  className={`h-full rounded-full transition-all duration-500 ${
                    statusStyles(result.status).bar
                  }`}
                  style={{ width: `${result.readiness_score}%` }}
                />
              </div>

              <p className="mt-3 text-sm leading-relaxed text-[#0F172A]">
                {renderBi(result.summary_kh, result.summary_en)}
              </p>
            </div>

            {/* Detected Fields Checklist */}
            <div className="border-b border-[#E2E8F0] p-5">
              <h4 className="mb-3 text-sm font-bold text-[#0A2540]">
                {pickText(
                  language,
                  UI_TEXT.precheck.detectedFieldsTitle.kh,
                  UI_TEXT.precheck.detectedFieldsTitle.en
                )}
              </h4>
              <div className="space-y-2.5">
                {result.detected_fields.map((field, idx) => {
                  const isValid = field.status === "valid";
                  const isWarn = field.status === "warning";
                  return (
                    <div
                      key={idx}
                      className="flex items-start gap-3 rounded-xl border border-[#E2E8F0] p-3.5"
                    >
                      {isValid ? (
                        <CheckCircle2 className="mt-0.5 h-5 w-5 shrink-0 text-[#15803D]" />
                      ) : isWarn ? (
                        <AlertCircle className="mt-0.5 h-5 w-5 shrink-0 text-[#B45309]" />
                      ) : (
                        <XCircle className="mt-0.5 h-5 w-5 shrink-0 text-[#B91C1C]" />
                      )}
                      <div className="flex-1 space-y-0.5">
                        <div className="flex flex-wrap items-center justify-between gap-2">
                          <span className="text-sm font-semibold text-[#0F172A]">
                            {renderBi(field.field_name_kh, field.field_name_en)}
                          </span>
                          <span className="rounded bg-slate-100 px-2 py-0.5 font-mono text-[11px] font-medium text-[#0F172A]">
                            {field.detected_value}
                          </span>
                        </div>
                        <p className="text-xs text-[#475569]">
                          {renderBi(field.note_kh, field.note_en)}
                        </p>
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>

            {/* Correction Tips */}
            <div className="p-5">
              <h4 className="mb-3 text-sm font-bold text-[#0A2540]">
                {pickText(
                  language,
                  UI_TEXT.precheck.correctionTipsTitle.kh,
                  UI_TEXT.precheck.correctionTipsTitle.en
                )}
              </h4>
              <div className="space-y-2.5">
                {result.correction_tips.map((tip, idx) => (
                  <div
                    key={idx}
                    className="rounded-xl border border-[#FEF3C7] bg-[#FEF3C7]/45 p-3.5 text-xs"
                  >
                    <div className="font-bold text-[#0F172A]">
                      {renderBi(tip.title_kh, tip.title_en)}
                    </div>
                    <p className="mt-1 text-[#475569]">
                      {renderBi(tip.detail_kh, tip.detail_en)}
                    </p>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}
      </section>
    </div>
  );
}
