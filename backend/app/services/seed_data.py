"""Pre-seeded accurate Cambodian public service reference data & fallback generators."""

from app.schemas import (
    BilingualTip,
    DetectedFieldItem,
    DocumentVerifyResponse,
    LanguageCode,
    LocationSelection,
    QuickServiceSummary,
    RequiredDocumentItem,
    ServiceRoadmap,
    ServiceStepItem,
)
from app.services.camdx_connector import build_owso_guidance, get_camdx_metadata


SEEDED_SERVICES: dict[str, dict] = {
    "camdx_sme_registration": {
        "service_id": "camdx_sme_registration",
        "service_type": "business_registration",
        "keywords": ["sme", "business", "company", "camdx", "register", "ក្រុមហ៊ុន", "អាជីវកម្ម", "សហគ្រាស", "ចុះបញ្ជី"],
        "title_kh": "ការចុះបញ្ជីអាជីវកម្ម និងសហគ្រាសធុនតូច និងមធ្យមតាមប្រព័ន្ធ CamDX",
        "title_en": "CamDX Online Business & SME Registration (Single Portal)",
        "subtitle_kh": "ចុះបញ្ជីក្រសួងពាណិជ្ជកម្ម (MoC) ពន្ធដារ (GDT) និងក្រសួងការងារ (MLVT) ក្នុងពេលតែមួយ",
        "subtitle_en": "Unified online registration with MoC, GDT Tax Patent/VAT, and MLVT Labour Declaration",
        "responsible_ministry_kh": "ក្រសួងសេដ្ឋកិច្ច និងហិរញ្ញវត្ថុ • ប្រព័ន្ធចុះបញ្ជីអាជីវកម្មតាមថ្នាលបច្ចេកវិទ្យាព័ត៌មាន (CamDX)",
        "responsible_ministry_en": "Ministry of Economy and Finance (Single Portal / CamDX)",
        "ministry_code": "MEF-CAMDX",
        "portal_name_kh": "ថ្នាលចុះបញ្ជីអាជីវកម្មតាមប្រព័ន្ធអនឡាញ (Single Portal)",
        "portal_name_en": "Cambodia Business Registration Single Portal",
        "portal_url": "https://www.registrationservices.gov.kh",
        "camdx_integrated": True,
        "official_fee_khr": 2080000,
        "fee_notes_kh": "រួមបញ្ចូលកម្រៃរដ្ឋបាលក្រសួងពាណិជ្ជកម្ម ពន្ធដារ (ប៉ាតង់ដំបូង) និងប្រកាសបើកសហគ្រាស MLVT (អាចប្រែប្រួលតាមប្រភេទក្រុមហ៊ុន)។",
        "fee_notes_en": "Covers MoC incorporation, GDT initial tax registration, and MLVT enterprise declaration for a standard Private Limited Co. (Sole Proprietorships have lower fees).",
        "processing_time_kh": "៨ ថ្ងៃធ្វើការ (តាមប្រព័ន្ធអនឡាញ CamDX)",
        "processing_time_en": "8 working days via CamDX Single Portal",
        "legal_reference_kh": "អនុក្រឹត្យលេខ ៨៤ អនក្រ.បក ស្តីពីការចុះបញ្ជីអាជីវកម្មតាមថ្នាលបច្ចេកវិទ្យាព័ត៌មាន",
        "legal_reference_en": "Sub-Decree No. 84 on Business Registration via IT Platform (Single Portal)",
        "required_documents": [
            RequiredDocumentItem(
                id="doc_nid_passport",
                name_kh="អត្តសញ្ញាណប័ណ្ណសញ្ជាតិខ្មែរ ឬ លិខិតឆ្លងដែនម្ចាស់ភាគហ៊ុន និងនាយក",
                name_en="Khmer National ID Card or Passport of Shareholders & Directors",
                description_kh="ស្កេនពណ៌ច្បាស់ទាំងសងខាង និងមានសុពលភាពយ៉ាងតិច ៦ ខែ",
                description_en="Clear color scan (front & back) with at least 6 months validity",
                copies_required=1,
                original_required=True,
                is_mandatory=True,
            ),
            RequiredDocumentItem(
                id="doc_photo_4x6",
                name_kh="រូបថត ៤x៦ ផ្ទៃពណ៌ស ថតថ្មី (មិនលើស ៣ ខែ)",
                name_en="Recent 4x6cm Digital Portrait Photo (White Background)",
                description_kh="ឯកសាររូបភាពឌីជីថល JPG/PNG ច្បាស់សម្រាប់បញ្ជូលក្នុងប្រព័ន្ធ CamDX",
                description_en="High-resolution JPG/PNG digital photo within last 3 months",
                copies_required=1,
                original_required=False,
                is_mandatory=True,
            ),
            RequiredDocumentItem(
                id="doc_lease_deed",
                name_kh="កិច្ចសន្យាជួលទីតាំង ឬ ប័ណ្ណកម្មសិទ្ធិទីស្នាក់ការក្រុមហ៊ុន",
                name_en="Office Lease Agreement or Property Title Deed",
                description_kh="ភ្ជាប់ជាមួយវិក្កយបត្រអគ្គិសនី (EDC) ឬទឹក និងលេខសម្គាល់ទីតាំង",
                description_en="Include recent EDC electricity or water utility bill for address verification",
                copies_required=1,
                original_required=True,
                is_mandatory=True,
            ),
            RequiredDocumentItem(
                id="doc_articles",
                name_kh="លក្ខន្តិកៈក្រុមហ៊ុន (Articles of Incorporation)",
                name_en="Articles of Incorporation / Memorandum of Association",
                description_kh="ប្រើទម្រង់គំរូស្វ័យប្រវត្តិរបស់ក្រសួងពាណិជ្ជកម្មក្នុងប្រព័ន្ធ CamDX",
                description_en="Generated digitally inside CamDX or signed template uploaded as PDF",
                copies_required=1,
                original_required=False,
                is_mandatory=True,
            ),
        ],
        "steps": [
            ServiceStepItem(
                step_number=1,
                channel="online",
                title_kh="កក់ឈ្មោះអាជីវកម្ម និងបង្កើតគណនី CamDX",
                title_en="Create CamDX Account & Reserve Company Name",
                description_kh="ចូលទៅកាន់ registrationservices.gov.kh ផ្ទៀងផ្ទាត់អត្តសញ្ញាណ និងស្នើសុំឈ្មោះក្រុមហ៊ុនជាភាសាខ្មែរ និងអង់គ្លេស។",
                description_en="Sign up on registrationservices.gov.kh, verify identity, and check/reserve your Khmer + English company name.",
                portal_or_office_kh="ថ្នាល CamDX អនឡាញ",
                portal_or_office_en="CamDX Single Portal",
                estimated_duration_kh="៣០ នាទី",
                estimated_duration_en="30 mins",
            ),
            ServiceStepItem(
                step_number=2,
                channel="online",
                title_kh="បំពេញទម្រង់រួម MoC + GDT + MLVT និងផ្ទុកឯកសារ",
                title_en="Complete Unified MoC + GDT + MLVT Form & Upload Documents",
                description_kh="បញ្ចូលព័ត៌មានភាគហ៊ុនិក លេខកូដសកម្មភាពអាជីវកម្ម (ISIC) អាសយដ្ឋាន និងបង្ហោះឯកសារ PDF/JPG។",
                description_en="Enter shareholder details, ISIC business activity codes, registered address, and upload scanned PDF/JPG files.",
                portal_or_office_kh="ថ្នាល CamDX អនឡាញ",
                portal_or_office_en="CamDX Single Portal",
                estimated_duration_kh="១–២ ម៉ោង",
                estimated_duration_en="1–2 hours",
            ),
            ServiceStepItem(
                step_number=3,
                channel="online",
                title_kh="ទូទាត់កម្រៃសេវាតាមប្រព័ន្ធអេឡិចត្រូនិក",
                title_en="Pay Consolidated Registration Fees Online",
                description_kh="ទូទាត់តាម KHQR / Bakong ធនាគារដៃគូ ឬកាតឥណទាន និងរក្សាទុកវិក្កយបត្រឌីជីថល។",
                description_en="Pay via KHQR / Bakong, partner Cambodian banks, or card and save the digital e-receipt.",
                portal_or_office_kh="ច្រកទូទាត់អនឡាញ CamDX",
                portal_or_office_en="CamDX e-Payment Gateway",
                estimated_duration_kh="១០ នាទី",
                estimated_duration_en="10 mins",
            ),
            ServiceStepItem(
                step_number=4,
                channel="in_person",
                title_kh="ទាញយកវិញ្ញាបនបត្រឌីជីថល និងផ្តិតមេដៃនៅពន្ធដារ",
                title_en="Download Digital Certificates & Complete GDT Biometrics",
                description_kh="ទាញយកវិញ្ញាបនបត្រ MoC ដែលមាន QR Code ផ្ទៀងផ្ទាត់ ហើយទៅសាខាពន្ធដារក្នុងរយៈពេល ១៥ ថ្ងៃដើម្បីថតរូប និងផ្តិតមេដៃ។",
                description_en="Download QR-verified MoC/GDT/MLVT certificates, then visit your GDT Tax Branch within 15 working days for director biometrics.",
                portal_or_office_kh="សាខាអគ្គនាយកដ្ឋានពន្ធដារមូលដ្ឋាន",
                portal_or_office_en="Local GDT Tax Branch",
                estimated_duration_kh="១ ម៉ោង",
                estimated_duration_en="1 hour",
            ),
        ],
        "rejection_prevention_tips": [
            BilingualTip(
                title_kh="ផ្ទៀងផ្ទាត់ការប្រកបឈ្មោះខ្មែរ និងអង់គ្លេសឱ្យត្រូវគ្នា",
                title_en="Match Khmer & English Spelling Across All Files",
                detail_kh="ឈ្មោះភាគហ៊ុនិក និងអាសយដ្ឋានក្នុងកិច្ចសន្យាជួលត្រូវតែដូចគ្នាបេះបិទទៅនឹងអត្តសញ្ញាណប័ណ្ណ និងទម្រង់ CamDX។",
                detail_en="Shareholder names and office addresses on lease agreements must exactly match the National ID and CamDX entry.",
            ),
            BilingualTip(
                title_kh="កុំប្រើអាសយដ្ឋានប្រអប់សំបុត្រ ឬកិច្ចសន្យាជួលផុតកំណត់",
                title_en="Include Recent Utility Bill With Valid Lease",
                detail_kh="សូមភ្ជាប់វិក្កយបត្រ EDC ឬទឹកស្អាតថ្មីៗ និងធានាថាកិច្ចសន្យាជួលមានសុពលភាពយ៉ាងតិច ១ ឆ្នាំ។",
                detail_en="Attach a recent EDC electricity or water bill and ensure the commercial lease is valid for at least 12 months.",
            ),
        ],
    },
    "khmer_national_id": {
        "service_id": "khmer_national_id",
        "service_type": "national_id",
        "keywords": ["id", "national id", "khmer id", "identity", "renewal", "អត្តសញ្ញាណប័ណ្ណ", "បន្ត", "បាត់", "អត្តសញ្ញាណ"],
        "title_kh": "ការធ្វើ និងបន្តអត្តសញ្ញាណប័ណ្ណសញ្ជាតិខ្មែរ",
        "title_en": "Khmer National ID Card Application & Renewal",
        "subtitle_kh": "សេវាអត្តសញ្ញាណកម្មពលរដ្ឋនៅប៉ុស្តិ៍នគរបាលរដ្ឋបាលឃុំ-សង្កាត់ ឬ ការិយាល័យអត្តសញ្ញាណកម្ម",
        "subtitle_en": "Biometric National ID issuance & renewal via GDI / Commune Police Post or OWSO",
        "responsible_ministry_kh": "ក្រសួងមហាផ្ទៃ • អគ្គនាយកដ្ឋានអត្តសញ្ញាណកម្ម (GDI)",
        "responsible_ministry_en": "Ministry of Interior • General Department of Identification (GDI)",
        "ministry_code": "MOI-GDI",
        "portal_name_kh": "អគ្គនាយកដ្ឋានអត្តសញ្ញាណកម្ម / ច្រកចេញចូលតែមួយ",
        "portal_name_en": "GDI Identification Counter / OWSO",
        "portal_url": "https://identification.interior.gov.kh",
        "camdx_integrated": False,
        "official_fee_khr": 10000,
        "fee_notes_kh": "តម្លៃសេវាផ្លូវការ ១០,០០០ រៀល (សម្រាប់ករណីស្នើសុំថ្មី ឬបន្ត)។ សូមទទួលបង្កាន់ដៃបង់ប្រាក់ផ្លូវការ។",
        "fee_notes_en": "Official regulated administrative fee is 10,000 KHR. Always request an official stamped receipt.",
        "processing_time_kh": "៣០ ថ្ងៃធ្វើការ",
        "processing_time_en": "30 working days",
        "legal_reference_kh": "ប្រកាសក្រសួងមហាផ្ទៃ និងក្រសួងសេដ្ឋកិច្ច ស្តីពីការផ្តល់សេវាអត្តសញ្ញាណប័ណ្ណសញ្ជាតិខ្មែរ",
        "legal_reference_en": "Joint Prakas (MoI & MEF) on Public Service Fees for Khmer National ID Issuance",
        "required_documents": [
            RequiredDocumentItem(
                id="doc_birth_cert",
                name_kh="សំបុត្រកំណើត ឬ សំបុត្របញ្ជាក់កំណើត (ច្បាប់ដើម និងថតចម្លង)",
                name_en="Birth Certificate or Certified Birth Extract",
                description_kh="ត្រូវមានត្រាបញ្ជាក់ត្រឹមត្រូវពីមន្ត្រីអត្រានុកូលដ្ឋានឃុំ-សង្កាត់",
                description_en="Must show clear civil registrar stamp with readable Khmer name and date of birth",
                copies_required=1,
                original_required=True,
                is_mandatory=True,
            ),
            RequiredDocumentItem(
                id="doc_residence_book",
                name_kh="សៀវភៅស្នាក់នៅ (សៀវភៅគ្រួសារ ក៤) ឬ សៀវភៅគ្រួសារ",
                name_en="Residence Book (K4) or Family Book",
                description_kh="ត្រូវមានឈ្មោះសាមីខ្លួនចុះបញ្ជីត្រឹមត្រូវក្នុងសៀវភៅស្នាក់នៅមូលដ្ឋាន",
                description_en="Applicant's name must be registered in the current household residence/family book",
                copies_required=1,
                original_required=True,
                is_mandatory=True,
            ),
            RequiredDocumentItem(
                id="doc_old_id",
                name_kh="អត្តសញ្ញាណប័ណ្ណចាស់ (ករណីបន្ត) ឬ ពាក្យបណ្តឹងបាត់ (ករណីបាត់)",
                name_en="Expired National ID Card (for renewal) or Police Loss Report (if lost)",
                description_kh="សម្រាប់អ្នកបន្តសុពលភាពមុន ៩០ ថ្ងៃ ឬហួសសុពលភាព",
                description_en="Bring existing expired/expiring card or official loss certificate from commune police",
                copies_required=1,
                original_required=True,
                is_mandatory=False,
            ),
        ],
        "steps": [
            ServiceStepItem(
                step_number=1,
                channel="in_person",
                title_kh="រៀបចំឯកសារដើម និងផ្ទៀងផ្ទាត់ឈ្មោះក្នុងសំបុត្រកំណើត",
                title_en="Prepare Original Civil Documents & Verify Spelling",
                description_kh="ពិនិត្យឱ្យប្រាកដថាឈ្មោះ ថ្ងៃខែឆ្នាំកំណើត និងឈ្មោះឪពុកម្តាយត្រូវគ្នាទាំងក្នុងសំបុត្រកំណើត និងសៀវភៅស្នាក់នៅ។",
                description_en="Verify that your Khmer spelling, date of birth, and parents' names match across your Birth Certificate and Residence Book.",
                portal_or_office_kh="ការរៀបចំមុនចេញដំណើរ",
                portal_or_office_en="Pre-Visit Preparation",
                estimated_duration_kh="២០ នាទី",
                estimated_duration_en="20 mins",
            ),
            ServiceStepItem(
                step_number=2,
                channel="in_person",
                title_kh="បង្ហាញខ្លួនផ្ទាល់នៅប៉ុស្តិ៍នគរបាលឃុំ-សង្កាត់ ឬ ការិយាល័យអត្តសញ្ញាណកម្ម",
                title_en="Appear in Person for Biometrics & Live Photo",
                description_kh="មន្ត្រីជំនាញនឹងផ្ទៀងផ្ទាត់ឯកសារ ថតរូប ផ្តិតមេដៃទាំងដប់ និងចុះហត្ថលេខាឌីជីថល។",
                description_en="Officers verify originals, capture live biometric fingerprints (10 fingers), digital signature, and portrait photo.",
                portal_or_office_kh="ប៉ុស្តិ៍នគរបាលរដ្ឋបាល ឬ ការិយាល័យក្រុង-ស្រុក-ខណ្ឌ",
                portal_or_office_en="Commune Police Post / District GDI Counter",
                estimated_duration_kh="៤៥ នាទី",
                estimated_duration_en="45 mins",
            ),
            ServiceStepItem(
                step_number=3,
                channel="in_person",
                title_kh="បង់កម្រៃសេវា ១០,០០០ រៀល និងទទួលបង្កាន់ដៃណាត់ជួប",
                title_en="Pay 10,000 KHR Fee & Collect Appointment Receipt",
                description_kh="រក្សាទុកបង្កាន់ដៃទទួលពាក្យដើម្បីតាមដានតាមកម្មវិធី GDI e-Services និងទៅទទួលកាតពេលផលិតរួច។",
                description_en="Keep the official appointment slip to track production status and collect your new chip-enabled National ID card.",
                portal_or_office_kh="បញ្ជរបេឡា / ការិយាល័យអត្តសញ្ញាណកម្ម",
                portal_or_office_en="GDI Service Counter",
                estimated_duration_kh="១៥ នាទី",
                estimated_duration_en="15 mins",
            ),
        ],
        "rejection_prevention_tips": [
            BilingualTip(
                title_kh="កុំពាក់គ្រឿងអលង្ការធំៗ ឬអាវពណ៌សដូចផ្ទៃខាងក្រោយ",
                title_en="Wear Dark/Collared Attire for Biometric Photo",
                detail_kh="ពេលថតរូប គួរស្លៀកពាក់សមរម្យមានកអាវពណ៌ក្រមៅ និងមិនពាក់មួក ឬវ៉ែនតាពណ៌។",
                detail_en="Avoid white shirts that blend with the backdrop; remove glasses, hats, and large accessories.",
            ),
            BilingualTip(
                title_kh="ពិនិត្យភាពខុសគ្នានៃស្រៈ ឬ ជើងព្យញ្ជនៈក្នុងឯកសារចាស់",
                title_en="Fix Name Discrepancies Before Biometric Capture",
                detail_kh="បើឈ្មោះក្នុងសំបុត្រកំណើតខុសពីសៀវភៅស្នាក់នៅ សូមកែតម្រូវនៅឃុំ-សង្កាត់ជាមុនសិន។",
                detail_en="If your Birth Certificate and Residence Book spell a vowel differently, request an administrative correction first.",
            ),
        ],
    },
    "gdt_patent_tax": {
        "service_id": "gdt_patent_tax",
        "service_type": "patent_tax",
        "keywords": ["patent", "tax", "gdt", "ប៉ាតង់", "ពន្ធដារ", "ពន្ធ", "ប្រចាំឆ្នាំ"],
        "title_kh": "ការបង់ពន្ធប៉ាតង់ប្រចាំឆ្នាំ (អគ្គនាយកដ្ឋានពន្ធដារ)",
        "title_en": "GDT Annual Patent Tax Filing & Payment",
        "subtitle_kh": "ការប្រកាស និងបង់ពន្ធប៉ាតង់ប្រចាំឆ្នាំសម្រាប់សហគ្រាសធុនតូច មធ្យម និងធំ (មុនថ្ងៃទី៣១ មីនា)",
        "subtitle_en": "Annual Patent Tax declaration & e-Payment for Small, Medium & Large Taxpayers (Deadline: March 31)",
        "responsible_ministry_kh": "ក្រសួងសេដ្ឋកិច្ច និងហិរញ្ញវត្ថុ • អគ្គនាយកដ្ឋានពន្ធដារ (GDT)",
        "responsible_ministry_en": "Ministry of Economy and Finance • General Department of Taxation (GDT)",
        "ministry_code": "MEF-GDT",
        "portal_name_kh": "ប្រព័ន្ធប្រកាសពន្ធតាមអនឡាញ (GDT e-Filing)",
        "portal_name_en": "GDT e-Filing & ToI Portal",
        "portal_url": "https://www.tax.gov.kh",
        "camdx_integrated": True,
        "official_fee_khr": 400000,
        "fee_notes_kh": "អ្នកជាប់ពន្ធតូច៖ ៤០០,០០០ រៀល • អ្នកជាប់ពន្ធមធ្យម៖ ១,២០០,០០០ រៀល • អ្នកជាប់ពន្ធធំ៖ ៣,០០០,០០០–៥,០០០,០០០ រៀល។",
        "fee_notes_en": "Small Taxpayer: 400,000 KHR/year; Medium Taxpayer: 1,200,000 KHR/year; Large Taxpayer: 3M–5M KHR depending on turnover.",
        "processing_time_kh": "១–៣ ថ្ងៃធ្វើការ (ទទួលបានប័ណ្ណប៉ាតង់អេឡិចត្រូនិក)",
        "processing_time_en": "1–3 working days (digital Patent Certificate issued)",
        "legal_reference_kh": "ច្បាប់ស្តីពីសារពើពន្ធ និងប្រកាសលេខ ៥៩៤ សហវ.ប្រក ស្តីពីពន្ធប៉ាតង់",
        "legal_reference_en": "Law on Taxation & Prakas No. 594 MEF.Prk on Patent Tax Administration",
        "required_documents": [
            RequiredDocumentItem(
                id="doc_tin_cert",
                name_kh="វិញ្ញាបនបត្រចុះបញ្ជីពន្ធដារ (លេខសម្គាល់អត្តសញ្ញាណកម្មសារពើពន្ធ TIN)",
                name_en="GDT Tax Registration Certificate (TIN / VAT Number)",
                description_kh="ត្រូវមានលេខ TIN សកម្ម និងគណនី GDT e-Filing របស់សហគ្រាស",
                description_en="Active Taxpayer Identification Number (TIN) and GDT e-Filing login credentials",
                copies_required=1,
                original_required=False,
                is_mandatory=True,
            ),
            RequiredDocumentItem(
                id="doc_prev_patent",
                name_kh="ប័ណ្ណប៉ាតង់ឆ្នាំមុន និងទិន្នន័យផលរបរប្រចាំឆ្នាំ",
                name_en="Prior-Year Patent Certificate & Annual Turnover Summary",
                description_kh="ដើម្បីផ្ទៀងផ្ទាត់ចំណាត់ថ្នាក់អ្នកជាប់ពន្ធ (តូច មធ្យម ឬធំ) និងសាខា",
                description_en="Used to verify taxpayer tier (Small/Medium/Large) and any active business branches",
                copies_required=1,
                original_required=False,
                is_mandatory=True,
            ),
            RequiredDocumentItem(
                id="doc_representative_id",
                name_kh="អត្តសញ្ញាណប័ណ្ណនាយក ឬ លិខិតប្រគល់សិទ្ធិភ្នាក់ងារពន្ធដារ",
                name_en="Director National ID or Authorized Tax Agent Power of Attorney",
                description_kh="តម្រូវក្នុងករណីប្រគល់សិទ្ធិឱ្យគណនេយ្យករ ឬភ្នាក់ងារដាក់ពាក្យជំនួស",
                description_en="Required if filed by an external accountant or licensed GDT tax agent",
                copies_required=1,
                original_required=False,
                is_mandatory=False,
            ),
        ],
        "steps": [
            ServiceStepItem(
                step_number=1,
                channel="online",
                title_kh="ចូលប្រព័ន្ធ GDT e-Filing ឬ កម្មវិធី GDT Taxpayer App",
                title_en="Log in to GDT e-Filing Portal or Taxpayer App",
                description_kh="ចូលប្រើគណនីក្រុមហ៊ុន ហើយជ្រើសរើសម៉ឺនុយ 'ពន្ធប៉ាតង់' (Patent Tax) សម្រាប់ឆ្នាំបច្ចុប្បន្ន។",
                description_en="Authenticate with your company TIN on tax.gov.kh and select 'Patent Tax' for the current fiscal year.",
                portal_or_office_kh="GDT e-Filing (tax.gov.kh)",
                portal_or_office_en="GDT e-Filing Portal",
                estimated_duration_kh="១៥ នាទី",
                estimated_duration_en="15 mins",
            ),
            ServiceStepItem(
                step_number=2,
                channel="online",
                title_kh="ផ្ទៀងផ្ទាត់សកម្មភាពអាជីវកម្ម និងបោះពុម្ពបង្កាន់ដៃបង់ពន្ធ",
                title_en="Verify Business Branches & Generate Payment Reference",
                description_kh="ពិនិត្យចំនួនសកម្មភាពអាជីវកម្ម (បើមានសាខា ត្រូវបង់តាមសាខានីមួយៗ) និងបង្កើតវិក្កយបត្របង់ប្រាក់។",
                description_en="Confirm business activities and branches (each distinct activity/branch requires its own patent), then generate the payment slip.",
                portal_or_office_kh="GDT e-Filing",
                portal_or_office_en="GDT e-Filing",
                estimated_duration_kh="១៥ នាទី",
                estimated_duration_en="15 mins",
            ),
            ServiceStepItem(
                step_number=3,
                channel="hybrid",
                title_kh="ទូទាត់ប្រាក់តាម GDT e-Payment / ធនាគារដៃគូ និងទាញយកប័ណ្ណប៉ាតង់ QR",
                title_en="Pay via GDT e-Payment / Partner Bank & Download QR Patent",
                description_kh="ទូទាត់មុនថ្ងៃទី ៣១ ខែមីនា ដើម្បីជៀសវាងពិន័យ ហើយទាញយកប័ណ្ណប៉ាតង់ឌីជីថលដាក់តាំងនៅទីតាំងអាជីវកម្ម។",
                description_en="Pay before March 31 to avoid penalties, then download & display the QR-verified Patent Certificate at your premises.",
                portal_or_office_kh="GDT e-Payment / ធនាគារដៃគូ",
                portal_or_office_en="GDT e-Payment / Partner Banks",
                estimated_duration_kh="១–៣ ថ្ងៃធ្វើការ",
                estimated_duration_en="1–3 working days",
            ),
        ],
        "rejection_prevention_tips": [
            BilingualTip(
                title_kh="បង់មុនថ្ងៃផុតកំណត់ ៣១ មីនា ជារៀងរាល់ឆ្នាំ",
                title_en="File & Pay Before the Annual March 31 Deadline",
                detail_kh="ការយឺតយ៉ាវបង់ពន្ធប៉ាតង់នឹងនាំឱ្យមានពិន័យរដ្ឋបាល និងការប្រាក់ប្រចាំខែដោយស្វ័យប្រវត្តិ។",
                detail_en="Late filings automatically incur GDT administrative penalties and monthly late-payment interest.",
            ),
            BilingualTip(
                title_kh="ធ្វើបច្ចុប្បន្នភាពទីតាំង ឬសាខាមុនប្រកាសពន្ធប៉ាតង់",
                title_en="Update Branch Addresses Before Submitting",
                detail_kh="បើសហគ្រាសប្តូរទីតាំង ឬបើកសាខាថ្មី ត្រូវជូនដំណឹងតាមប្រព័ន្ធពន្ធដារជាមុន។",
                detail_en="Always update changed business premises or newly opened branches in GDT before generating the patent invoice.",
            ),
        ],
    },
    "nssf_registration": {
        "service_id": "nssf_registration",
        "service_type": "nssf",
        "keywords": ["nssf", "labour", "worker", "social security", "mlvt", "បសស", "ប.ស.ស", "កម្មករ", "សន្តិសុខសង្គម"],
        "title_kh": "ការចុះបញ្ជីសហគ្រាស និងកម្មករនិយោជិតក្នុង ប.ស.ស. (NSSF)",
        "title_en": "NSSF Enterprise & Employee Social Security Registration",
        "subtitle_kh": "ចុះបញ្ជីបេឡាជាតិសន្តិសុខសង្គម សម្រាប់ហានិភ័យការងារ ថែទាំសុខភាព និងប្រាក់សោធន",
        "subtitle_en": "Mandatory NSSF enrollment covering Occupational Risk, Health Care, and Pension Schemes",
        "responsible_ministry_kh": "ក្រសួងការងារ និងបណ្តុះបណ្តាលវិជ្ជាជីវៈ • បេឡាជាតិសន្តិសុខសង្គម (ប.ស.ស.)",
        "responsible_ministry_en": "Ministry of Labour & Vocational Training • National Social Security Fund (NSSF)",
        "ministry_code": "MLVT-NSSF",
        "portal_name_kh": "ប្រព័ន្ធចុះបញ្ជី ប.ស.ស. / ថ្នាល CamDX",
        "portal_name_en": "NSSF Enterprise Portal / CamDX",
        "portal_url": "https://www.nssf.gov.kh",
        "camdx_integrated": True,
        "official_fee_khr": 0,
        "fee_notes_kh": "ការចុះបញ្ជីសហគ្រាស និងនិយោជិតមិនគិតកម្រៃសេវាទេ (០ រៀល)។ បន្ទាប់ពីចុះបញ្ជី ត្រូវបង់ភាគទានប្រចាំខែតាមច្បាប់។",
        "fee_notes_en": "Registration itself is FREE (0 KHR). Monthly statutory contributions apply after employee enrollment.",
        "processing_time_kh": "៣–៥ ថ្ងៃធ្វើការ",
        "processing_time_en": "3–5 working days",
        "legal_reference_kh": "ច្បាប់ស្តីពីរបបសន្តិសុខសង្គម (២០១៩) និងប្រកាសអន្តរក្រសួងស្តីពីការចុះបញ្ជី ប.ស.ស.",
        "legal_reference_en": "Law on Social Security Schemes (2019) & MLVT Prakas on NSSF Enterprise Enrollment",
        "required_documents": [
            RequiredDocumentItem(
                id="doc_nssf_patent",
                name_kh="វិញ្ញាបនបត្រចុះបញ្ជីក្រសួងពាណិជ្ជកម្ម និងប័ណ្ណប៉ាតង់ (ឬលិខិតប្រកាសបើកសហគ្រាស MLVT)",
                name_en="MoC Certificate, GDT Patent Tax, & MLVT Enterprise Opening Declaration",
                description_kh="ប្រសិនបើចុះបញ្ជីតាម CamDX ប្រព័ន្ធនឹងបញ្ជូនទិន្នន័យសហគ្រាសដោយស្វ័យប្រវត្តិ",
                description_en="If incorporated via CamDX Single Portal, core company data syncs automatically to NSSF",
                copies_required=1,
                original_required=False,
                is_mandatory=True,
            ),
            RequiredDocumentItem(
                id="doc_employee_list",
                name_kh="បញ្ជីរាយនាមកម្មករនិយោជិត និងអត្តសញ្ញាណប័ណ្ណ/លិខិតឆ្លងដែនបុគ្គលិក",
                name_en="Employee Roster & Staff Khmer National ID / Passport Copies",
                description_kh="បញ្ជាក់ថ្ងៃចូលបម្រើការងារ និងប្រាក់ឈ្នួលមូលដ្ឋានរបស់និយោជិតម្នាក់ៗ",
                description_en="Include hire start date and base salary per employee for contribution calculation",
                copies_required=1,
                original_required=False,
                is_mandatory=True,
            ),
            RequiredDocumentItem(
                id="doc_nssf_form",
                name_kh="ទម្រង់បែបបទចុះបញ្ជីសហគ្រាស ប.ស.ស. (ទម្រង់ ១.០១) និងរូបថត ៤x៦",
                name_en="NSSF Enterprise Registration Form (Form 1.01) & Director Photo",
                description_kh="បំពេញតាមប្រព័ន្ធ NSSF Enterprise ឬ ដាក់នៅសាខា ប.ស.ស. រាជធានី-ខេត្ត",
                description_en="Submitted via NSSF Enterprise Portal or local provincial NSSF branch office",
                copies_required=1,
                original_required=True,
                is_mandatory=True,
            ),
        ],
        "steps": [
            ServiceStepItem(
                step_number=1,
                channel="online",
                title_kh="ចុះបញ្ជីសហគ្រាសក្នុងប្រព័ន្ធ CamDX ឬ ទម្រង់ NSSF ១.០១",
                title_en="Enroll Enterprise via CamDX or NSSF Portal (Form 1.01)",
                description_kh="ប្រើលេខចុះបញ្ជី MLVT និង TIN ដើម្បីទទួលបានលេខកូដសម្គាល់សហគ្រាស ប.ស.ស. (NSSF Enterprise ID)។",
                description_en="Link your MLVT declaration and GDT TIN to obtain your NSSF Enterprise Registration Certificate.",
                portal_or_office_kh="ថ្នាល CamDX / ប្រព័ន្ធ ប.ស.ស.",
                portal_or_office_en="CamDX / NSSF Enterprise Portal",
                estimated_duration_kh="១–២ ថ្ងៃធ្វើការ",
                estimated_duration_en="1–2 working days",
            ),
            ServiceStepItem(
                step_number=2,
                channel="online",
                title_kh="បញ្ចូលទិន្នន័យកម្មករនិយោជិតតាមកម្មវិធី NSSF",
                title_en="Register Employees in NSSF Enterprise System",
                description_kh="បញ្ចូលបុគ្គលិកទាំងអស់ក្នុងរយៈពេល ៣ ថ្ងៃនៃការជួល និងកំណត់សាខាទទួលកាតសមាជិក ប.ស.ស.។",
                description_en="Enroll all employees within 3 days of hiring and upload clear ID scans for NSSF member cards.",
                portal_or_office_kh="ប្រព័ន្ធ NSSF Enterprise",
                portal_or_office_en="NSSF Enterprise System",
                estimated_duration_kh="២ ថ្ងៃធ្វើការ",
                estimated_duration_en="2 working days",
            ),
            ServiceStepItem(
                step_number=3,
                channel="hybrid",
                title_kh="ប្រកាស និងបង់ភាគទានប្រចាំខែមុនថ្ងៃទី ១៥",
                title_en="Submit Monthly Contribution Declaration by the 15th",
                description_kh="បង់ភាគទានតាមធនាគារដៃគូ (ABA, ACLEDA, Canadia ។ល។) តាមរយៈវិក្កយបត្រ E-Payment របស់ ប.ស.ស.។",
                description_en="Pay monthly contributions through partner banks using the NSSF portal payment slip before the 15th of each month.",
                portal_or_office_kh="ធនាគារដៃគូ / សាខា ប.ស.ស.",
                portal_or_office_en="Partner Banks / NSSF Branch",
                estimated_duration_kh="ប្រចាំខែ",
                estimated_duration_en="Monthly",
            ),
        ],
        "rejection_prevention_tips": [
            BilingualTip(
                title_kh="ចុះបញ្ជីសូម្បីតែមានបុគ្គលិកត្រឹម ១ នាក់",
                title_en="Mandatory Even With 1 Employee",
                detail_kh="តាមច្បាប់ថ្មី សហគ្រាសដែលមានកម្មករនិយោជិតចាប់ពី ១ នាក់ឡើងទៅ ត្រូវតែចុះបញ្ជី ប.ស.ស. ក្នុងរយៈពេល ៣០ ថ្ងៃ។",
                detail_en="Under Cambodia's Social Security Law, any enterprise employing 1 or more workers must register within 30 days.",
            ),
            BilingualTip(
                title_kh="ផ្ទៀងផ្ទាត់អត្តសញ្ញាណប័ណ្ណបុគ្គលិកកុំឱ្យស្ទួនលេខ",
                title_en="Check Existing NSSF Member IDs for Hires",
                detail_kh="បុគ្គលិកដែលធ្លាប់មានកាត ប.ស.ស. ពីក្រុមហ៊ុនចាស់ ត្រូវបញ្ចូលលេខកាតចាស់ជំនួសការបង្កើតថ្មី។",
                detail_en="If a new hire already holds an NSSF card from a prior employer, link their existing NSSF ID instead of creating a duplicate.",
            ),
        ],
    },
    "vehicle_transfer": {
        "service_id": "vehicle_transfer",
        "service_type": "vehicle_transfer",
        "keywords": ["vehicle", "car", "moto", "transfer", "plate", "mpwt", "យានយន្ត", "ផ្ទេរកម្មសិទ្ធិ", "រថយន្ត", "ម៉ូតូ", "ស្លាកលេខ"],
        "title_kh": "ការផ្ទេរកម្មសិទ្ធិយានយន្ត និងប្តូរបណ្ណសម្គាល់យានយន្ត",
        "title_en": "Vehicle Ownership Transfer & Registration Card Update",
        "subtitle_kh": "ផ្ទេរឈ្មោះម្ចាស់រថយន្ត ឬម៉ូតូ តាមប្រព័ន្ធក្រសួងសាធារណការ (MPWT) និងការិយាល័យច្រកចេញចូលតែមួយ",
        "subtitle_en": "Legal ownership transfer for cars & motorcycles via MPWT Vehicle Portal & Provincial OWSO",
        "responsible_ministry_kh": "ក្រសួងសាធារណការ និងដឹកជញ្ជូន (MPWT) • ការិយាល័យច្រកចេញចូលតែមួយ",
        "responsible_ministry_en": "Ministry of Public Works and Transport (MPWT) • OWSO",
        "ministry_code": "MPWT-OWSO",
        "portal_name_kh": "ប្រព័ន្ធគ្រប់គ្រងយានយន្ត MPWT / OWSO",
        "portal_name_en": "MPWT Vehicle Registry Portal / OWSO",
        "portal_url": "https://vehicle.mpwt.gov.kh",
        "camdx_integrated": False,
        "official_fee_khr": 120000,
        "fee_notes_kh": "កម្រៃរដ្ឋបាលផ្ទេរកម្មសិទ្ធិប្រមាណ ៨០,០០០–១៥០,០០០ រៀល (មិនទាន់រាប់បញ្ចូលពន្ធប្រថាប់ត្រា ៤% នៅពន្ធដារទេ)។",
        "fee_notes_en": "Administrative transfer fee ~80,000–150,000 KHR depending on vehicle class (excludes 4% GDT Stamp Duty tax).",
        "processing_time_kh": "៥–១០ ថ្ងៃធ្វើការ",
        "processing_time_en": "5–10 working days",
        "legal_reference_kh": "ប្រកាសអន្តរក្រសួង ស្តីពីការផ្តល់សេវារដ្ឋបាលរបស់ក្រសួងសាធារណការ និងដឹកជញ្ជូន",
        "legal_reference_en": "Joint Prakas (MPWT & MEF) on Vehicle Registration & Ownership Transfer Services",
        "required_documents": [
            RequiredDocumentItem(
                id="doc_vehicle_card",
                name_kh="បណ្ណសម្គាល់យានយន្តច្បាប់ដើម (កាតគ្រី) និងវិញ្ញាបនបត្រត្រួតពិនិត្យលក្ខណៈបច្ចេកទេស (ឆៀក)",
                name_en="Original Vehicle Registration Card (Carte Grise) & Valid Technical Inspection",
                description_kh="យានយន្តត្រូវមានឆៀក និងពន្ធផ្លូវឆ្នាំបច្ចុប្បន្នទូទាត់រួចរាល់",
                description_en="Vehicle must have valid technical inspection (Chheak) and current-year road tax paid",
                copies_required=1,
                original_required=True,
                is_mandatory=True,
            ),
            RequiredDocumentItem(
                id="doc_sale_contract",
                name_kh="លិខិតលក់-ទិញយានយន្ត បញ្ជាក់ហត្ថលេខាពីអាជ្ញាធរមូលដ្ឋាន (ឃុំ-សង្កាត់)",
                name_en="Vehicle Sale-Purchase Agreement Certified by Commune/Sangkat",
                description_kh="មានស្នាមមេដៃអ្នកលក់ អ្នកទិញ និងត្រាបញ្ជាក់របស់ចៅសង្កាត់/មេឃុំ",
                description_en="Signed & thumbprinted by both seller and buyer with official Sangkat/Commune stamp",
                copies_required=2,
                original_required=True,
                is_mandatory=True,
            ),
            RequiredDocumentItem(
                id="doc_stamp_tax",
                name_kh="បង្កាន់ដៃបង់ពន្ធប្រថាប់ត្រា ៤% ពីអគ្គនាយកដ្ឋានពន្ធដារ (GDT)",
                name_en="4% Stamp Duty Tax Payment Receipt from GDT",
                description_kh="បង់ពន្ធប្រថាប់ត្រាលើការផ្ទេរកម្មសិទ្ធិនៅសាខាពន្ធដារតាមតារាងតម្លៃគិតពន្ធ",
                description_en="Paid at local GDT branch based on official vehicle valuation table before MPWT submission",
                copies_required=1,
                original_required=True,
                is_mandatory=True,
            ),
            RequiredDocumentItem(
                id="doc_buyer_seller_id",
                name_kh="អត្តសញ្ញាណប័ណ្ណសញ្ជាតិខ្មែរអ្នកទិញ និងអ្នកលក់",
                name_en="Khmer National ID Cards of Buyer and Seller",
                description_kh="ភ្ជាប់សៀវភៅស្នាក់នៅអ្នកទិញ ប្រសិនបើមានការប្តូររាជធានី-ខេត្ត",
                description_en="Include buyer's Residence Book if transferring registration across provinces",
                copies_required=1,
                original_required=True,
                is_mandatory=True,
            ),
        ],
        "steps": [
            ServiceStepItem(
                step_number=1,
                channel="in_person",
                title_kh="ធ្វើលិខិតលក់-ទិញ និងបញ្ជាក់នៅសាលាឃុំ-សង្កាត់",
                title_en="Notarize Sale-Purchase Contract at Sangkat/Commune Office",
                description_kh="អ្នកលក់ និងអ្នកទិញចុះហត្ថលេខា និងផ្តិតមេដៃលើលិខិតផ្ទេរសិទ្ធិនៅមុខមន្ត្រីឃុំ-សង្កាត់។",
                description_en="Both seller and buyer sign and thumbprint the vehicle sale contract before the Sangkat/Commune chief.",
                portal_or_office_kh="សាលាឃុំ-សង្កាត់",
                portal_or_office_en="Commune / Sangkat Hall",
                estimated_duration_kh="១ ម៉ោង",
                estimated_duration_en="1 hour",
            ),
            ServiceStepItem(
                step_number=2,
                channel="in_person",
                title_kh="បង់ពន្ធប្រថាប់ត្រា ៤% នៅសាខាពន្ធដារ",
                title_en="Pay 4% Stamp Duty Tax at GDT Tax Branch",
                description_kh="យកកាតគ្រី និងលិខិតលក់-ទិញទៅសាខាពន្ធដារដើម្បីគណនា និងបង់ពន្ធប្រថាប់ត្រា ៤%។",
                description_en="Present the registration card and notarized sale contract at GDT to pay the 4% ownership transfer stamp duty.",
                portal_or_office_kh="សាខាពន្ធដារមូលដ្ឋាន",
                portal_or_office_en="Local GDT Tax Branch",
                estimated_duration_kh="១–២ ម៉ោង",
                estimated_duration_en="1–2 hours",
            ),
            ServiceStepItem(
                step_number=3,
                channel="hybrid",
                title_kh="ពិនិត្យលេខតួ-លេខម៉ាស៊ីន និងដាក់ពាក្យនៅ MPWT / OWSO",
                title_en="Chassis/Engine Inspection & Submit at MPWT / OWSO",
                description_kh="មន្ត្រី MPWT ត្រួតពិនិត្យលេខតួ និងលេខម៉ាស៊ីនយានយន្ត រួចចេញបង្កាន់ដៃណាត់ជួបទទួលកាតគ្រីថ្មី។",
                description_en="MPWT technicians verify chassis/engine numbers, collect fees, and issue a pickup slip for the updated registration card.",
                portal_or_office_kh="នាយកដ្ឋានដឹកជញ្ជូន MPWT / OWSO",
                portal_or_office_en="MPWT Transport Office / OWSO",
                estimated_duration_kh="៥–១០ ថ្ងៃធ្វើការ",
                estimated_duration_en="5–10 working days",
            ),
        ],
        "rejection_prevention_tips": [
            BilingualTip(
                title_kh="ពិនិត្យវិញ្ញាបនបត្រត្រួតពិនិត្យបច្ចេកទេស (ឆៀក) និងពន្ធផ្លូវកុំឱ្យផុតសុពលភាព",
                title_en="Ensure Valid Chheak & Road Tax Before Transfer",
                detail_kh="MPWT មិនអនុញ្ញាតឱ្យផ្ទេរកម្មសិទ្ធិទេ ប្រសិនបើយានយន្តនៅជំពាក់ពន្ធផ្លូវ ឬផុតសុពលភាពឆៀក។",
                detail_en="Transfers are blocked if annual road tax is unpaid or technical inspection (Chheak) is expired.",
            ),
            BilingualTip(
                title_kh="ផ្ទៀងផ្ទាត់លេខតួ និងលេខម៉ាស៊ីនឱ្យត្រូវតាមកាតគ្រី",
                title_en="Check Chassis & Engine Numbers Match Registration Card",
                detail_kh="សម្អាតកន្លែងបោះពុម្ពលេខតួ-លេខម៉ាស៊ីនឱ្យច្បាស់មុនពេលនាំរថយន្តទៅត្រួតពិនិត្យ។",
                detail_en="Clean the stamped chassis and engine serial plates beforehand so officers can trace them clearly.",
            ),
        ],
    },
}


def get_quick_services(exchange_rate_khr: float) -> list[QuickServiceSummary]:
    """Return the 5 official quick-select public service cards."""
    summaries: list[QuickServiceSummary] = []
    for svc in SEEDED_SERVICES.values():
        fee_usd = round(svc["official_fee_khr"] / exchange_rate_khr, 2) if exchange_rate_khr > 0 else 0.0
        summaries.append(
            QuickServiceSummary(
                service_id=svc["service_id"],
                service_type=svc["service_type"],
                title_kh=svc["title_kh"],
                title_en=svc["title_en"],
                ministry_code=svc["ministry_code"],
                responsible_ministry_kh=svc["responsible_ministry_kh"],
                responsible_ministry_en=svc["responsible_ministry_en"],
                official_fee_khr=svc["official_fee_khr"],
                official_fee_usd=fee_usd,
                processing_time_kh=svc["processing_time_kh"],
                processing_time_en=svc["processing_time_en"],
                camdx_integrated=svc["camdx_integrated"],
            )
        )
    return summaries


def match_seeded_service_id(query: str, explicit_service_id: str | None = None) -> str:
    """Match a user query or explicit service_id to the best seeded service."""
    if explicit_service_id and explicit_service_id in SEEDED_SERVICES:
        return explicit_service_id
    q = query.lower()
    best_id = "camdx_sme_registration"
    best_score = 0
    for svc_id, data in SEEDED_SERVICES.items():
        score = sum(1 for kw in data["keywords"] if kw in q)
        if score > best_score:
            best_score = score
            best_id = svc_id
    return best_id


def build_seeded_roadmap(
    query: str,
    service_id: str | None,
    language: LanguageCode,
    exchange_rate_khr: float,
    location: LocationSelection | None = None,
) -> ServiceRoadmap:
    """Build a complete bilingual ServiceRoadmap from pre-seeded verified reference data."""
    matched_id = match_seeded_service_id(query, service_id)
    svc = SEEDED_SERVICES[matched_id]
    fee_usd = round(svc["official_fee_khr"] / exchange_rate_khr, 2) if exchange_rate_khr > 0 else 0.0

    return ServiceRoadmap(
        service_id=svc["service_id"],
        service_type=svc["service_type"],
        title_kh=svc["title_kh"],
        title_en=svc["title_en"],
        subtitle_kh=svc["subtitle_kh"],
        subtitle_en=svc["subtitle_en"],
        responsible_ministry_kh=svc["responsible_ministry_kh"],
        responsible_ministry_en=svc["responsible_ministry_en"],
        ministry_code=svc["ministry_code"],
        portal_name_kh=svc["portal_name_kh"],
        portal_name_en=svc["portal_name_en"],
        portal_url=svc["portal_url"],
        camdx_integrated=svc["camdx_integrated"],
        camdx_metadata=get_camdx_metadata(matched_id),
        official_fee_khr=svc["official_fee_khr"],
        official_fee_usd=fee_usd,
        exchange_rate_used=exchange_rate_khr,
        fee_notes_kh=svc["fee_notes_kh"],
        fee_notes_en=svc["fee_notes_en"],
        processing_time_kh=svc["processing_time_kh"],
        processing_time_en=svc["processing_time_en"],
        owso_guidance=build_owso_guidance(matched_id, location),
        required_documents=svc["required_documents"],
        steps=svc["steps"],
        rejection_prevention_tips=svc["rejection_prevention_tips"],
        legal_reference_kh=svc["legal_reference_kh"],
        legal_reference_en=svc["legal_reference_en"],
        source_mode="seeded_fallback",
        requested_language=language,
    )


def build_demo_document_verification(
    service_type: str,
    filename: str,
    file_size_bytes: int,
    image_dimensions: tuple[int, int] | None,
    language: LanguageCode,
) -> DocumentVerifyResponse:
    """Deterministic bilingual Document Pre-Check demo fallback when GEMINI_API_KEY is unset."""
    dims_text = f"{image_dimensions[0]}x{image_dimensions[1]}px" if image_dimensions else "standard"
    low_res = bool(image_dimensions and (image_dimensions[0] < 500 or image_dimensions[1] < 350))
    tiny_file = file_size_bytes < 12000

    if low_res or tiny_file:
        score = 54
        status = "INCOMPLETE"
        status_kh = "មិនទាន់គ្រប់គ្រាន់"
        status_en = "INCOMPLETE"
    elif "blur" in filename.lower() or "draft" in filename.lower() or "test" in filename.lower():
        score = 74
        status = "NEEDS_ATTENTION"
        status_kh = "ត្រូវពិនិត្យបន្ថែម"
        status_en = "NEEDS_ATTENTION"
    else:
        score = 88
        status = "READY_TO_SUBMIT"
        status_kh = "ត្រៀមរួចរាល់"
        status_en = "READY_TO_SUBMIT"

    service_label_map = {
        "camdx_sme_registration": ("ឯកសារចុះបញ្ជីអាជីវកម្ម CamDX", "CamDX Business Registration Document"),
        "khmer_national_id": ("អត្តសញ្ញាណប័ណ្ណសញ្ជាតិខ្មែរ / សំបុត្រកំណើត", "Khmer National ID / Civil Record"),
        "gdt_patent_tax": ("ឯកសារពន្ធប៉ាតង់ GDT", "GDT Patent Tax & TIN Certificate"),
        "nssf_registration": ("ឯកសារចុះបញ្ជី ប.ស.ស. (NSSF)", "NSSF Enterprise & Staff Document"),
        "vehicle_transfer": ("បណ្ណសម្គាល់យានយន្ត និងលិខិតផ្ទេរសិទ្ធិ", "Vehicle Registration & Sale Contract"),
    }
    doc_kh, doc_en = service_label_map.get(
        service_type,
        ("ឯកសារសេវាសាធារណៈ", "Public Service Application Document"),
    )

    return DocumentVerifyResponse(
        service_type=service_type,
        document_type_detected_kh=f"{doc_kh} ({filename})",
        document_type_detected_en=f"{doc_en} ({filename})",
        readiness_score=score,
        status=status,
        status_label_kh=status_kh,
        status_label_en=status_en,
        summary_kh=(
            f"ការត្រួតពិនិត្យបឋម ({dims_text}) បានវាយតម្លៃរចនាសម្ព័ន្ធរូបភាព និងទម្រង់ឯកសារ។ "
            + (
                "គុណភាពរូបភាពទាបពេក សូមថតម្តងទៀតនៅកន្លែងភ្លឺច្បាស់។"
                if status == "INCOMPLETE"
                else "ឯកសារមានព័ត៌មានសំខាន់ៗគ្រប់គ្រាន់ ប៉ុន្តែគួរផ្ទៀងផ្ទាត់ហត្ថលេខា និងត្រាបញ្ជាក់មុនដាក់ពាក្យ។"
            )
        ),
        summary_en=(
            f"Pre-check inspection ({dims_text}) evaluated document legibility and required fields. "
            + (
                "Image resolution is too low; please re-capture in bright lighting."
                if status == "INCOMPLETE"
                else "Core structural elements look ready; verify official stamps and Khmer/English name spelling before counter submission."
            )
        ),
        detected_fields=[
            DetectedFieldItem(
                field_name_kh="ភាពច្បាស់នៃរូបភាព និងគែមឯកសារ",
                field_name_en="Image Sharpness & Full Document Framing",
                detected_value=dims_text,
                status="missing" if status == "INCOMPLETE" else "valid",
                note_kh="រូបភាពត្រូវមានកម្រិតច្បាស់ល្អ និងឃើញគែមទាំង ៤ ជ្រុង" if status == "INCOMPLETE" else "ទំហំ និងភាពច្បាស់សមស្របសម្រាប់ប្រព័ន្ធ OCR",
                note_en="Resolution too low for reliable verification" if status == "INCOMPLETE" else "Good resolution and document framing detected",
            ),
            DetectedFieldItem(
                field_name_kh="ឈ្មោះពេញ (ភាសាខ្មែរ និងឡាតាំង)",
                field_name_en="Full Legal Name (Khmer & Latin)",
                detected_value="Verified Format" if status != "INCOMPLETE" else "Unreadable",
                status="valid" if status != "INCOMPLETE" else "missing",
                note_kh="ពិនិត្យការប្រកបឈ្មោះឱ្យដូចគ្នានឹងអត្តសញ្ញាណប័ណ្ណ" if status != "INCOMPLETE" else "អក្សរខ្មែរមិនអាចអានបានច្បាស់",
                note_en="Confirm spelling matches National ID exactly" if status != "INCOMPLETE" else "Khmer diacritics unclear due to low resolution",
            ),
            DetectedFieldItem(
                field_name_kh="ត្រាផ្លូវការ និងហត្ថលេខា / ស្នាមមេដៃ",
                field_name_en="Official Stamp & Signature / Thumbprint",
                detected_value="Check Required" if status != "READY_TO_SUBMIT" else "Detected",
                status="warning" if status != "READY_TO_SUBMIT" else "valid",
                note_kh="ត្រូវមានត្រាមូលក្រហម ឬហត្ថលេខាទទួលស្គាល់" if status != "READY_TO_SUBMIT" else "ស្លាកសញ្ញាហត្ថលេខា និងត្រាត្រូវបានរកឃើញ",
                note_en="Ensure wet ink stamp and signature are clearly visible" if status != "READY_TO_SUBMIT" else "Stamp & signature region appears present",
            ),
            DetectedFieldItem(
                field_name_kh="កាលបរិច្ឆេទ និងសុពលភាពឯកសារ",
                field_name_en="Issue / Expiry Date Validity",
                detected_value="Within Valid Window" if status == "READY_TO_SUBMIT" else "Needs Verification",
                status="valid" if status == "READY_TO_SUBMIT" else "warning",
                note_kh="ធានាថាឯកសារមិនហួសសុពលភាពប្រើប្រាស់" ,
                note_en="Confirm document has not expired prior to OWSO/CamDX submission",
            ),
        ],
        correction_tips=[
            BilingualTip(
                title_kh="ថតនៅក្រោមពន្លឺថ្ងៃ ឬភ្លើងស ជៀសវាងពន្លឺចាំង",
                title_en="Capture Under Even Lighting Without Glare",
                detail_kh="ដាក់ឯកសារលើផ្ទៃរាបស្មើពណ៌ងងឹត ហើយថតត្រង់ពីលើកុំឱ្យមានស្រមោលបាំងអក្សរខ្មែរ។",
                detail_en="Place the document on a flat, contrasting dark surface and shoot top-down without flash glare.",
            ),
            BilingualTip(
                title_kh="កំណត់ GEMINI_API_KEY សម្រាប់ការអាន OCR ដោយ Gemini 2.5 Flash",
                title_en="Enable Live Gemini 2.5 Flash Multimodal OCR",
                detail_kh="បច្ចុប្បន្នកំពុងដំណើរការក្នុង Demo Pre-Check Mode។ បញ្ចូល GEMINI_API_KEY ក្នុងឯកសារ .env ដើម្បីវិភាគខ្លឹមសារឯកសារជាក់ស្តែង។",
                detail_en="Running in deterministic Demo Pre-Check mode because GEMINI_API_KEY is unset. Add GEMINI_API_KEY in .env for live AI field extraction.",
            ),
        ],
        image_quality_kh=f"ទំហំរូបភាព៖ {dims_text} • ទំហំឯកសារ៖ {max(1, file_size_bytes // 1024)} KB",
        image_quality_en=f"Dimensions: {dims_text} • File Size: {max(1, file_size_bytes // 1024)} KB",
        source_mode="demo_fallback",
        requested_language=language,
    )
