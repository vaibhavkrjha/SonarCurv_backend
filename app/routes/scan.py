from fastapi import APIRouter
from app.services.virustotal import query_virustotal
from app.services.otx import query_otx
from app.services.circl import query_circl_hashlookup
from app.services.utils import detect_ioc_type, parse_results

router = APIRouter()

@router.post("/")
def scan_iocs(data: dict):
    iocs = data.get("iocs", [])
    results = []
    for ioc in iocs:
        ioc_type = detect_ioc_type(ioc)
        vt = query_virustotal(ioc, ioc_type)
        otx = query_otx(ioc, ioc_type)
        circl = query_circl_hashlookup(ioc) if ioc_type == "file" else None
        parsed = parse_results(ioc, ioc_type, vt, otx, circl)
        results.append(parsed)
    return {"results": results}
