import requests

API_KEY = "a7450baa3fe724c92ad5a424b296edc56a7f7ef35f171048c60b749f76294127"  # 🔑 Replace with your OTX API key
HEADERS = {"X-OTX-API-KEY": API_KEY}

def query_otx(ioc, ioc_type):
    otx_urls = {
        "ip_address": f"https://otx.alienvault.com/api/v1/indicators/IPv4/{ioc}/general",
        "domain": f"https://otx.alienvault.com/api/v1/indicators/domain/{ioc}/general",
        "url": f"https://otx.alienvault.com/api/v1/indicators/url/{ioc}/general",
        "file": f"https://otx.alienvault.com/api/v1/indicators/file/{ioc}/general",
    }
    url = otx_urls.get(ioc_type)
    if not url:
        return None
    try:
        r = requests.get(url, headers=HEADERS, timeout=15)
        if r.status_code == 200:
            return r.json()
    except Exception as e:
        print(f"[OTX ERROR] {e}")
    return None
