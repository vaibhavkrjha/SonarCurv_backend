import requests

API_KEY = "634ad7f0676159baa0ddfa025e6d413d2fa72fe77842a64fc9683521dd2e520b"  # 🔑 Replace with your VT API key
HEADERS = {"x-apikey": API_KEY}

def query_virustotal(ioc, ioc_type):
    vt_urls = {
        "ip_address": f"https://www.virustotal.com/api/v3/ip_addresses/{ioc}",
        "domain": f"https://www.virustotal.com/api/v3/domains/{ioc}",
        "url": f"https://www.virustotal.com/api/v3/urls/{requests.utils.quote(ioc)}",
        "file": f"https://www.virustotal.com/api/v3/files/{ioc}",
    }
    url = vt_urls.get(ioc_type)
    if not url:
        return None
    try:
        r = requests.get(url, headers=HEADERS, timeout=15)
        if r.status_code == 200:
            return r.json()
    except Exception as e:
        print(f"[VT ERROR] {e}")
    return None
