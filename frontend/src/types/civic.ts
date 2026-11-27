export type LanguageCode = "kh" | "en";

export interface LocationSelection {
  province_code?: string;
  province_kh?: string;
  province_en?: string;
  district_code?: string;
  district_kh?: string;
  district_en?: string;
  commune_code?: string;
  commune_kh?: string;
  commune_en?: string;
  village_code?: string;
  village_kh?: string;
  village_en?: string;
}

export interface RequiredDocumentItem {
  id: string;
  name_kh: string;
  name_en: string;
  description_kh: string;
  description_en: string;
  copies_required: number;
  original_required: boolean;
  is_mandatory: boolean;
}

export interface ServiceStepItem {
  step_number: number;
  channel: "online" | "in_person" | "hybrid";
  title_kh: string;
  title_en: string;
  description_kh: string;
  description_en: string;
  portal_or_office_kh: string;
  portal_or_office_en: string;
  estimated_duration_kh: string;
  estimated_duration_en: string;
}

export interface BilingualTip {
  title_kh: string;
  title_en: string;
  detail_kh: string;
  detail_en: string;
}

export interface CamDXServiceMetadata {
  xroad_service_code: string;
  subsystem_code: string;
  provider_agency_code: string;
  provider_agency_kh: string;
  provider_agency_en: string;
  single_portal_url: string;
  integrated_agencies: string[];
  schema_version: string;
}

export interface OWSOGuidance {
  office_name_kh: string;
  office_name_en: string;
  jurisdiction_level_kh: string;
  jurisdiction_level_en: string;
  location_label_kh: string;
  location_label_en: string;
  service_hours_kh: string;
  service_hours_en: string;
  advice_kh: string;
  advice_en: string;
}

export interface ServiceRoadmap {
  service_id: string;
  service_type: string;
  title_kh: string;
  title_en: string;
  subtitle_kh: string;
  subtitle_en: string;
  responsible_ministry_kh: string;
  responsible_ministry_en: string;
  ministry_code: string;
  portal_name_kh: string;
  portal_name_en: string;
  portal_url: string;
  camdx_integrated: boolean;
  camdx_metadata: CamDXServiceMetadata;
  official_fee_khr: number;
  official_fee_usd: number;
  exchange_rate_used: number;
  fee_notes_kh: string;
  fee_notes_en: string;
  processing_time_kh: string;
  processing_time_en: string;
  owso_guidance?: OWSOGuidance | null;
  required_documents: RequiredDocumentItem[];
  steps: ServiceStepItem[];
  rejection_prevention_tips: BilingualTip[];
  legal_reference_kh: string;
  legal_reference_en: string;
  source_mode: "gemini" | "seeded_fallback";
  requested_language: LanguageCode;
}

export interface QuickServiceSummary {
  service_id: string;
  service_type: string;
  title_kh: string;
  title_en: string;
  ministry_code: string;
  responsible_ministry_kh: string;
  responsible_ministry_en: string;
  official_fee_khr: number;
  official_fee_usd: number;
  processing_time_kh: string;
  processing_time_en: string;
  camdx_integrated: boolean;
}

export interface DetectedFieldItem {
  field_name_kh: string;
  field_name_en: string;
  detected_value: string;
  status: "valid" | "warning" | "missing";
  note_kh: string;
  note_en: string;
}

export interface DocumentVerifyResponse {
  service_type: string;
  document_type_detected_kh: string;
  document_type_detected_en: string;
  readiness_score: number;
  status: "READY_TO_SUBMIT" | "NEEDS_ATTENTION" | "INCOMPLETE";
  status_label_kh: string;
  status_label_en: string;
  summary_kh: string;
  summary_en: string;
  detected_fields: DetectedFieldItem[];
  correction_tips: BilingualTip[];
  image_quality_kh: string;
  image_quality_en: string;
  source_mode: "gemini_vision" | "demo_fallback";
  requested_language: LanguageCode;
}

export interface ExchangeRateResponse {
  currency_pair: string;
  rate_khr: number;
  buy_rate_khr?: number | null;
  sell_rate_khr?: number | null;
  effective_date: string;
  source: string;
  is_live: boolean;
}

export interface LocationRecord {
  code: string;
  type_kh: string;
  type_en: string;
  name_kh: string;
  name_en: string;
  parent_code?: string | null;
  province_code?: string | null;
  district_code?: string | null;
  commune_code?: string | null;
  postal_code?: string | null;
}

export interface LocationsResponse {
  dataset_id: string;
  level: "province" | "district" | "commune" | "village" | "raw";
  total: number;
  page: number;
  page_size: number;
  is_live: boolean;
  source: string;
  items: LocationRecord[];
  raw_records: Record<string, unknown>[];
}

export interface DatasetCatalogItem {
  id: string;
  title_kh: string;
  title_en: string;
  description_kh: string;
  description_en: string;
  organization_kh: string;
  organization_en: string;
  category_kh: string;
  category_en: string;
  updated_at: string;
  formats: string[];
  api_url: string;
  record_count?: number | null;
}

export interface DatasetsResponse {
  total: number;
  page: number;
  page_size: number;
  is_live: boolean;
  source: string;
  datasets: DatasetCatalogItem[];
}

export interface ChecklistResponse {
  id: string;
  service_id: string;
  service_title_kh: string;
  service_title_en: string;
  language: LanguageCode;
  location_summary: string;
  items: RequiredDocumentItem[];
  checked_item_ids: string[];
  notes: string;
  completion_percent: number;
  created_at: string;
  updated_at: string;
}
