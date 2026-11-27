import {
  ChecklistResponse,
  DatasetsResponse,
  DocumentVerifyResponse,
  ExchangeRateResponse,
  LanguageCode,
  LocationSelection,
  LocationsResponse,
  QuickServiceSummary,
  RequiredDocumentItem,
  ServiceRoadmap,
} from "@/types/civic";

const API_BASE =
  process.env.NEXT_PUBLIC_API_BASE_URL?.replace(/\/$/, "") ||
  "http://localhost:8005";

async function apiFetch<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    ...init,
    headers: {
      ...(init?.body instanceof FormData
        ? {}
        : { "Content-Type": "application/json" }),
      ...(init?.headers || {}),
    },
    cache: "no-store",
  });
  if (!res.ok) {
    const detail = await res.text();
    throw new Error(`API ${res.status}: ${detail || res.statusText}`);
  }
  return res.json() as Promise<T>;
}

export async function getQuickServices(): Promise<QuickServiceSummary[]> {
  return apiFetch<QuickServiceSummary[]>("/api/services");
}

export async function navigateService(params: {
  query: string;
  service_id?: string;
  language: LanguageCode;
  location?: LocationSelection;
}): Promise<ServiceRoadmap> {
  return apiFetch<ServiceRoadmap>("/api/navigate-service", {
    method: "POST",
    body: JSON.stringify(params),
  });
}

export async function verifyDocument(params: {
  file: File;
  service_type: string;
  language: LanguageCode;
}): Promise<DocumentVerifyResponse> {
  const form = new FormData();
  form.append("file", params.file);
  form.append("service_type", params.service_type);
  form.append("language", params.language);
  return apiFetch<DocumentVerifyResponse>("/api/verify-document", {
    method: "POST",
    body: form,
  });
}

export async function getExchangeRate(): Promise<ExchangeRateResponse> {
  return apiFetch<ExchangeRateResponse>("/api/dataef/exchange-rate");
}

export async function getLocations(params: {
  level: "province" | "district" | "commune" | "village" | "raw";
  province_code?: string;
  district_code?: string;
  commune_code?: string;
  search?: string;
  page?: number;
  page_size?: number;
}): Promise<LocationsResponse> {
  const qs = new URLSearchParams();
  qs.set("level", params.level);
  if (params.province_code) qs.set("province_code", params.province_code);
  if (params.district_code) qs.set("district_code", params.district_code);
  if (params.commune_code) qs.set("commune_code", params.commune_code);
  if (params.search) qs.set("search", params.search);
  if (params.page) qs.set("page", String(params.page));
  if (params.page_size) qs.set("page_size", String(params.page_size));
  return apiFetch<LocationsResponse>(`/api/dataef/locations?${qs.toString()}`);
}

export async function getDatasets(params?: {
  search?: string;
  page?: number;
  page_size?: number;
}): Promise<DatasetsResponse> {
  const qs = new URLSearchParams();
  if (params?.search) qs.set("search", params.search);
  if (params?.page) qs.set("page", String(params.page));
  if (params?.page_size) qs.set("page_size", String(params.page_size));
  return apiFetch<DatasetsResponse>(`/api/dataef/datasets?${qs.toString()}`);
}

export async function createChecklist(params: {
  service_id: string;
  service_title_kh: string;
  service_title_en: string;
  language: LanguageCode;
  location_summary: string;
  items: RequiredDocumentItem[];
  checked_item_ids: string[];
  notes?: string;
}): Promise<ChecklistResponse> {
  return apiFetch<ChecklistResponse>("/api/checklists", {
    method: "POST",
    body: JSON.stringify(params),
  });
}

export async function updateChecklist(
  checklistId: string,
  params: {
    checked_item_ids?: string[];
    notes?: string;
    language?: LanguageCode;
  }
): Promise<ChecklistResponse> {
  return apiFetch<ChecklistResponse>(`/api/checklists/${checklistId}`, {
    method: "PATCH",
    body: JSON.stringify(params),
  });
}
