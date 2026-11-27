"""CamDX Service Registry & Single Portal Connector (X-Road ready schemas)."""

from app.schemas import CamDXServiceMetadata, LocationSelection, OWSOGuidance


CAMDX_SERVICE_REGISTRY: dict[str, CamDXServiceMetadata] = {
    "camdx_sme_registration": CamDXServiceMetadata(
        xroad_service_code="KH/GOV/CAMDX/OBR/registerBusinessEntity/v1",
        subsystem_code="SINGLE-PORTAL-OBR",
        provider_agency_code="MEF-MOC-GDT-MLVT",
        provider_agency_kh="ក្រសួងសេដ្ឋកិច្ច និងហិរញ្ញវត្ថុ • ក្រសួងពាណិជ្ជកម្ម • អគ្គនាយកដ្ឋានពន្ធដារ • ក្រសួងការងារ",
        provider_agency_en="MEF • Ministry of Commerce (MoC) • General Department of Taxation (GDT) • MLVT",
        single_portal_url="https://www.registrationservices.gov.kh",
        integrated_agencies=["MoC", "GDT", "MLVT", "NSSF", "MISTI", "CDC"],
    ),
    "khmer_national_id": CamDXServiceMetadata(
        xroad_service_code="KH/GOV/MOI/GDI/citizenIdentityService/v2",
        subsystem_code="GDI-NID-REGISTRY",
        provider_agency_code="MOI-GDI",
        provider_agency_kh="អគ្គនាយកដ្ឋានអត្តសញ្ញាណកម្ម (ក្រសួងមហាផ្ទៃ)",
        provider_agency_en="General Department of Identification (Ministry of Interior)",
        single_portal_url="https://identification.interior.gov.kh",
        integrated_agencies=["MOI-GDI", "OWSO", "Sangkat/Commune Police"],
    ),
    "gdt_patent_tax": CamDXServiceMetadata(
        xroad_service_code="KH/GOV/MEF/GDT/patentTaxRenewal/v1",
        subsystem_code="GDT-E-FILING",
        provider_agency_code="MEF-GDT",
        provider_agency_kh="អគ្គនាយកដ្ឋានពន្ធដារ (ក្រសួងសេដ្ឋកិច្ច និងហិរញ្ញវត្ថុ)",
        provider_agency_en="General Department of Taxation (Ministry of Economy and Finance)",
        single_portal_url="https://www.tax.gov.kh",
        integrated_agencies=["GDT", "MoC", "Bakong / Partner Banks"],
    ),
    "nssf_registration": CamDXServiceMetadata(
        xroad_service_code="KH/GOV/MLVT/NSSF/enterpriseEnrollment/v1",
        subsystem_code="NSSF-ENTERPRISE-PORTAL",
        provider_agency_code="MLVT-NSSF",
        provider_agency_kh="បេឡាជាតិសន្តិសុខសង្គម (ប.ស.ស.) • ក្រសួងការងារ និងបណ្តុះបណ្តាលវិជ្ជាជីវៈ",
        provider_agency_en="National Social Security Fund (NSSF) • Ministry of Labour and Vocational Training",
        single_portal_url="https://www.nssf.gov.kh",
        integrated_agencies=["NSSF", "MLVT", "CamDX Single Portal"],
    ),
    "vehicle_transfer": CamDXServiceMetadata(
        xroad_service_code="KH/GOV/MPWT/GDPT/vehicleOwnershipTransfer/v1",
        subsystem_code="MPWT-VEHICLE-REGISTRY",
        provider_agency_code="MPWT-GDPT",
        provider_agency_kh="ក្រសួងសាធារណការ និងដឹកជញ្ជូន • ការិយាល័យច្រកចេញចូលតែមួយ",
        provider_agency_en="Ministry of Public Works and Transport (MPWT) • OWSO",
        single_portal_url="https://vehicle.mpwt.gov.kh",
        integrated_agencies=["MPWT", "GDT", "OWSO"],
    ),
}


def get_camdx_metadata(service_id: str) -> CamDXServiceMetadata:
    """Return CamDX X-Road metadata for a known service or default Single Portal schema."""
    return CAMDX_SERVICE_REGISTRY.get(
        service_id,
        CamDXServiceMetadata(
            xroad_service_code="KH/GOV/CAMDX/PORTAL/publicServiceLookup/v1",
            subsystem_code="CAMDX-DIGITAL-GOV",
            provider_agency_code="DGC-CAMDX",
            provider_agency_kh="គណៈកម្មាធិការរដ្ឋាភិបាលឌីជីថល • ប្រព័ន្ធ CamDX",
            provider_agency_en="Digital Government Committee • CamDX Exchange",
            single_portal_url="https://www.registrationservices.gov.kh",
            integrated_agencies=["CamDX", "OWSO", "DataEF"],
        ),
    )


def build_owso_guidance(
    service_id: str,
    location: LocationSelection | None,
) -> OWSOGuidance | None:
    """Compute local One Window Service Office (OWSO) guidance from DataEF location."""
    if not location or not (location.province_kh or location.province_en):
        return None

    prov_kh = location.province_kh or location.province_en or ""
    prov_en = location.province_en or location.province_kh or ""
    dist_kh = location.district_kh or location.district_en or ""
    dist_en = location.district_en or location.district_kh or ""
    comm_kh = location.commune_kh or location.commune_en or ""
    comm_en = location.commune_en or location.commune_kh or ""
    vill_kh = location.village_kh or location.village_en or ""
    vill_en = location.village_en or location.village_kh or ""

    parts_kh = [p for p in [vill_kh, comm_kh, dist_kh, prov_kh] if p]
    parts_en = [p for p in [vill_en, comm_en, dist_en, prov_en] if p]
    loc_label_kh = " • ".join(parts_kh)
    loc_label_en = ", ".join(parts_en)

    if service_id == "camdx_sme_registration":
        return OWSOGuidance(
            office_name_kh=f"ច្រកចេញចូលតែមួយតាមប្រព័ន្ធអនឡាញ CamDX (ប្រចាំ{prov_kh})",
            office_name_en=f"CamDX Single Portal Online + Provincial Tax/GDT Desk ({prov_en})",
            jurisdiction_level_kh="ថ្នាក់ជាតិ (CamDX អនឡាញ ១០០%) និងសាខាពន្ធដារខេត្ត/ខណ្ឌ",
            jurisdiction_level_en="National Online Portal (100% CamDX) + Local Tax Branch",
            location_label_kh=loc_label_kh,
            location_label_en=loc_label_en,
            service_hours_kh="ប្រព័ន្ធអនឡាញ ២៤/៧ • សាខាពន្ធដារ៖ ច័ន្ទ–សុក្រ ០៧:៣០–១៧:០០",
            service_hours_en="Portal 24/7 • Tax Branch Biometrics: Mon–Fri 07:30–17:00",
            advice_kh=(
                f"ទីតាំងអាជីវកម្មនៅ {dist_kh or prov_kh} អាចដាក់ពាក្យតាម registrationservices.gov.kh ដោយផ្ទាល់។ "
                "បន្ទាប់ពីអនុម័ត សូមទៅសាខាពន្ធដារមូលដ្ឋានដើម្បីថតរូប និងផ្តិតមេដៃម្ចាស់ក្រុមហ៊ុន។"
            ),
            advice_en=(
                f"Businesses located in {dist_en or prov_en} file 100% online via registrationservices.gov.kh. "
                "After approval, visit the local GDT Tax Branch for director photo & biometric verification."
            ),
        )

    if service_id == "khmer_national_id":
        target_kh = comm_kh or dist_kh or prov_kh
        target_en = comm_en or dist_en or prov_en
        return OWSOGuidance(
            office_name_kh=f"ប៉ុស្តិ៍នគរបាលរដ្ឋបាល{target_kh} ឬ ការិយាល័យអត្តសញ្ញាណកម្ម {dist_kh or prov_kh}",
            office_name_en=f"Administrative Police Post ({target_en}) / District Identification Office ({dist_en or prov_en})",
            jurisdiction_level_kh="ថ្នាក់ឃុំ-សង្កាត់ ឬ ក្រុង-ស្រុក-ខណ្ឌ",
            jurisdiction_level_en="Commune/Sangkat Police Post or District/Khan GDI Counter",
            location_label_kh=loc_label_kh,
            location_label_en=loc_label_en,
            service_hours_kh="ច័ន្ទ–សៅរ៍ (ពេលព្រឹក) • ០៧:៣០–១១:៣០ និង ១៤:០០–១៧:០០",
            service_hours_en="Mon–Fri (plus Sat morning) • 07:30–11:30 & 14:00–17:00",
            advice_kh=(
                f"សម្រាប់ប្រជាពលរដ្ឋរស់នៅ {target_kh} សូមនាំសៀវភៅស្នាក់នៅ/សៀវភៅគ្រួសារ និងអត្តសញ្ញាណប័ណ្ណចាស់ "
                "ទៅផ្តិតមេដៃ និងថតរូបផ្ទាល់នៅទីតាំងចុះឈ្មោះមូលដ្ឋាន។"
            ),
            advice_en=(
                f"Residents of {target_en} must appear in person with their Residence/Family Book and expired ID "
                "for live biometric capture at the local police post or OWSO identification booth."
            ),
        )

    owso_unit_kh = dist_kh or prov_kh
    owso_unit_en = dist_en or prov_en
    return OWSOGuidance(
        office_name_kh=f"ការិយាល័យច្រកចេញចូលតែមួយ (OWSO) {owso_unit_kh}",
        office_name_en=f"One Window Service Office (OWSO) — {owso_unit_en}",
        jurisdiction_level_kh="រដ្ឋបាលក្រុង-ស្រុក-ខណ្ឌ / រាជធានី-ខេត្ត",
        jurisdiction_level_en="District / Khan / Provincial OWSO Jurisdiction",
        location_label_kh=loc_label_kh,
        location_label_en=loc_label_en,
        service_hours_kh="ច័ន្ទ–សុក្រ • ០៧:៣០–១១:៣០ និង ១៤:០០–១៧:៣០",
        service_hours_en="Mon–Fri • 07:30–11:30 & 14:00–17:30",
        advice_kh=(
            f"សូមដាក់ពាក្យ និងបង់កម្រៃសេវាតាមបង្កាន់ដៃផ្លូវការនៅការិយាល័យច្រកចេញចូលតែមួយ {owso_unit_kh} "
            "ដើម្បីធានាតម្លៃត្រឹមត្រូវ និងកាលបរិច្ឆេទទទួលឯកសារច្បាស់លាស់។"
        ),
        advice_en=(
            f"Submit documents and request an official printed fee receipt at OWSO {owso_unit_en} "
            "to guarantee regulated pricing and tracked turnaround dates."
        ),
    )
