import { LanguageCode } from "@/types/civic";

export const UI_TEXT = {
  trustStrip:
    "ប្រព័ន្ធជំនួយការសេវាសាធារណៈឌីជីថល • Cambodia Digital Public Service Assistant (CamDX & DataEF Integrated)",
  appTitle: {
    kh: "KhmerGov Copilot",
    en: "KhmerGov Copilot",
  },
  appSubtitle: {
    kh: "ជំនួយការឆ្លាតវៃសម្រាប់សេវាសាធារណៈ និងការពិនិត្យឯកសារកម្ពុជា",
    en: "AI Public Service & Document Navigator for Cambodia",
  },
  nbcRateLabel: {
    kh: "អត្រា NBC",
    en: "NBC Rate",
  },
  liveTag: {
    kh: "ផ្ទាល់",
    en: "LIVE",
  },
  fallbackTag: {
    kh: "យោង",
    en: "REF",
  },
  tabs: {
    navigator: {
      kh: "ជំនួយការស្វែងរកសេវាសាធារណៈ",
      en: "Service Navigator",
    },
    precheck: {
      kh: "ពិនិត្យឯកសារមុនដាក់ពាក្យ",
      en: "Document Pre-Check",
    },
    opendata: {
      kh: "ទិន្នន័យបើកចំហ DataEF",
      en: "Open Data Explorer",
    },
  },
  sideBySideLabel: {
    kh: "បង្ហាញពីរភាសា / Side-by-Side (KH + EN)",
    en: "បង្ហាញពីរភាសា / Side-by-Side (KH + EN)",
  },
  navigator: {
    promptHeading: {
      kh: "តើអ្នកត្រូវការសេវាសាធារណៈអ្វីថ្ងៃនេះ?",
      en: "Which Cambodian public service do you need today?",
    },
    promptPlaceholder: {
      kh: "ឧទាហរណ៍៖ ខ្ញុំចង់ចុះបញ្ជីអាជីវកម្ម SME តាម CamDX នៅខណ្ឌចំការមន ឬ បន្តអត្តសញ្ញាណប័ណ្ណសញ្ជាតិខ្មែរ...",
      en: "e.g., I want to register a new SME via CamDX in Chamkar Mon, or renew my Khmer National ID...",
    },
    findGuidanceBtn: {
      kh: "ស្វែងរកផែនទីសេវាសាធារណៈ",
      en: "Generate Service Roadmap",
    },
    generatingBtn: {
      kh: "កំពុងរៀបចំផែនទីសេវា...",
      en: "Generating Roadmap...",
    },
    quickServicesHeading: {
      kh: "សេវាសាធារណៈសំខាន់ៗទាំង ៥",
      en: "5 Official Quick-Select Services",
    },
    locationHeading: {
      kh: "ទីតាំងរដ្ឋបាលភូមិសាស្ត្រ (DataEF Gazetteer)",
      en: "Jurisdiction & OWSO Locator (DataEF API)",
    },
    locationHint: {
      kh: "ជ្រើសរើសទីតាំងដើម្បីកំណត់ការិយាល័យច្រកចេញចូលតែមួយ (OWSO) ប្រចាំមូលដ្ឋានរបស់អ្នក",
      en: "Select your administrative division to identify your local One Window Service Office (OWSO).",
    },
    province: { kh: "រាជធានី-ខេត្ត", en: "Province / Capital" },
    district: { kh: "ក្រុង-ស្រុក-ខណ្ឌ", en: "District / Khan" },
    commune: { kh: "ឃុំ-សង្កាត់", en: "Commune / Sangkat" },
    village: { kh: "ភូមិ", en: "Village" },
    selectPlaceholder: { kh: "-- ជ្រើសរើស --", en: "-- Select --" },
    officialFee: { kh: "កម្រៃសេវាផ្លូវការ", en: "Official Fee" },
    processingTime: { kh: "រយៈពេលផ្តល់សេវា", en: "Processing Time" },
    portalLabel: { kh: "ប្រព័ន្ធ / បញ្ជរផ្តល់សេវា", en: "Official Portal / Counter" },
    owsoCardTitle: {
      kh: "ការិយាល័យច្រកចេញចូលតែមួយប្រចាំតំបន់ (OWSO)",
      en: "Local One Window Service Office (OWSO)",
    },
    checklistTitle: {
      kh: "បញ្ជីផ្ទៀងផ្ទាត់ឯកសារតម្រូវ",
      en: "Required Document Checklist",
    },
    saveChecklist: {
      kh: "រក្សាទុកបញ្ជីក្នុងម៉ាស៊ីនមេ",
      en: "Save Checklist",
    },
    savedBadge: {
      kh: "បានរក្សាទុក",
      en: "Saved",
    },
    printPdf: {
      kh: "បោះពុម្ព / រក្សាទុក PDF",
      en: "Print / Save PDF",
    },
    stepsTitle: {
      kh: "លំដាប់លំដោយនៃការដាក់ពាក្យ (អនឡាញ និងផ្ទាល់)",
      en: "Step-by-Step Procedure (Online vs. In-Person)",
    },
    tipsTitle: {
      kh: "គន្លឹះការពារការបដិសេធឯកសារនៅបញ្ជរ",
      en: "Counter Rejection-Prevention Tips",
    },
    camdxSchemaTitle: {
      kh: "ព័ត៌មានស្តង់ដារ CamDX X-Road",
      en: "CamDX X-Road Integration Schema",
    },
    mandatory: { kh: "ចាំបាច់", en: "Mandatory" },
    optional: { kh: "តាមករណី", en: "If Applicable" },
    originalReq: { kh: "ត្រូវមានច្បាប់ដើម", en: "Original Required" },
    onlineChannel: { kh: "អនឡាញ", en: "Online" },
    inPersonChannel: { kh: "ទៅផ្ទាល់", en: "In-Person" },
    hybridChannel: { kh: "ចម្រុះ", en: "Hybrid" },
  },
  precheck: {
    heading: {
      kh: "ការត្រួតពិនិត្យឯកសារដោយ AI មុនពេលទៅបញ្ជរ",
      en: "AI Document Pre-Check Before Visiting Counter",
    },
    subheading: {
      kh: "ថតរូប ឬផ្ទុកឡើងនូវអត្តសញ្ញាណប័ណ្ណ ទម្រង់បែបបទ ឬកិច្ចសន្យា ដើម្បីឱ្យ Gemini Vision ផ្ទៀងផ្ទាត់ភាពពេញលេញជាមុន។",
      en: "Snap or upload your National ID, registration form, or contract for instant Gemini Vision readiness scoring.",
    },
    selectServiceLabel: {
      kh: "ប្រភេទសេវាសាធារណៈគោលដៅ",
      en: "Target Public Service",
    },
    dropzoneTitle: {
      kh: "ទម្លាក់រូបភាពឯកសារនៅទីនេះ ឬចុចដើម្បីជ្រើសរើស",
      en: "Drop document image here or tap to browse",
    },
    dropzoneHint: {
      kh: "គាំទ្រ JPG, PNG, WEBP (អតិបរមា 10MB) • អាចថតផ្ទាល់តាមកាមេរ៉ាទូរស័ព្ទ",
      en: "Supports JPG, PNG, WEBP (max 10MB) • Mobile camera capture supported",
    },
    takePhotoBtn: {
      kh: "ថតរូបតាមកាមេរ៉ា",
      en: "Capture with Camera",
    },
    chooseFileBtn: {
      kh: "ជ្រើសរើសឯកសារ",
      en: "Choose File",
    },
    runCheckBtn: {
      kh: "វិភាគភាពត្រៀមរួចរាល់ដោយ AI",
      en: "Run AI Document Pre-Check",
    },
    analyzingBtn: {
      kh: "កំពុងវិភាគឯកសារ...",
      en: "Inspecting Document...",
    },
    readinessScore: {
      kh: "ពិន្ទុភាពត្រៀមរួចរាល់",
      en: "Readiness Score",
    },
    detectedFieldsTitle: {
      kh: "លទ្ធផលផ្ទៀងផ្ទាត់ធាតុសំខាន់ៗ",
      en: "Detected Fields & Verification Checklist",
    },
    correctionTipsTitle: {
      kh: "អនុសាសន៍កែលម្អមុនដាក់ពាក្យ",
      en: "Actionable Correction Tips",
    },
  },
  opendata: {
    heading: {
      kh: "ប្រព័ន្ធទិន្នន័យបើកចំហក្រសួងសេដ្ឋកិច្ច និងហិរញ្ញវត្ថុ (DataEF)",
      en: "MEF Data Exchange Open Data Explorer (DataEF)",
    },
    subheading: {
      kh: "រុករកទិន្នន័យបើកចំហសាធារណៈរបស់រាជរដ្ឋាភិបាលកម្ពុជា និងកូដរដ្ឋបាលភូមិសាស្ត្រផ្លូវការ។",
      en: "Explore live Cambodia public datasets from data.mef.gov.kh and inspect official administrative division records.",
    },
    searchPlaceholder: {
      kh: "ស្វែងរកសំណុំទិន្នន័យ DataEF (ឧ. NSSF, Tax, Population)...",
      en: "Search DataEF open datasets (e.g., NSSF, Tax, Trade, Banking)...",
    },
    datasetsTitle: {
      kh: "កាតាឡុកទិន្នន័យបើកចំហ",
      en: "Public Datasets Catalog",
    },
    divisionsTitle: {
      kh: "ទិន្នន័យបញ្ជីភូមិសាស្ត្រកម្ពុជា (pd_66a8603a00604c000123e147)",
      en: "Cambodia Administrative Divisions Live Viewer (pd_66a8603a00604c000123e147)",
    },
    filterPlaceholder: {
      kh: "ត្រងតាមឈ្មោះ ឬកូដភូមិ...",
      en: "Filter by village name or code...",
    },
  },
} as const;

export function pickText(
  lang: LanguageCode,
  kh: string,
  en: string
): string {
  return lang === "kh" ? kh : en;
}

export function formatKhr(amount: number): string {
  return `${amount.toLocaleString("en-US")} ៛`;
}

export function formatUsd(amount: number): string {
  return `$${amount.toLocaleString("en-US", {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  })}`;
}
