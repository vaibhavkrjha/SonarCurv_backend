def detect_ioc_type(ioc):
    """
    Detects if IOC is IP, domain, URL, or file hash
    """
    if ioc.startswith("http"):
        return "url"
    elif all(c.isdigit() or c == "." for c in ioc):
        return "ip_address"
    elif len(ioc) in [32, 40, 64]:  # md5, sha1, sha256
        return "file"
    elif "." in ioc:
        return "domain"
    return "unknown"


def parse_results(ioc, ioc_type, vt, otx, circl):
    """
    Parses IOC results from VirusTotal, OTX, and CIRCL
    """
    # VirusTotal stats
    vt_stats = (
        vt.get("data", {})
        .get("attributes", {})
        .get("last_analysis_stats", {})
        if vt
        else {}
    )
    total_engines = sum(vt_stats.values()) if vt_stats else 0
    malicious = vt_stats.get("malicious", 0)

    # Vendor-specific results
    results = (
        vt.get("data", {})
        .get("attributes", {})
        .get("last_analysis_results", {})
        if vt
        else {}
    )

    ms_detection = results.get("Microsoft", {}).get("result", "undetected")
    cs_detection = results.get("CrowdStrike", {}).get("result", "undetected")

    # Severity %
    severity_pct = (
        round((malicious / total_engines) * 100, 2) if total_engines > 0 else 0
    )

    # OTX pulses
    pulses = otx.get("pulse_info", {}).get("count", 0) if otx else 0

    # CIRCL presence
    circl_flag = "Yes" if circl else "No"

    return {
        "IOC": ioc,
        "Type": ioc_type,
        "VT_Malicious": malicious,
        "Total_Engines": total_engines,
        "Severity": severity_pct,
        "MicrosoftDetection": ms_detection,
        "CrowdStrikeDetection": cs_detection,
        "OTX_Pulses": pulses,
        "In_CIRCL_Dataset": circl_flag,
    }
