import requests

def query_circl_hashlookup(hash_value):
    """
    Queries CIRCL hash lookup API for MD5, SHA1, SHA256
    """
    for algo in ["md5", "sha1", "sha256"]:
        url = f"https://hashlookup.circl.lu/api/lookup/{algo}/{hash_value}"
        try:
            r = requests.get(url, timeout=15)
            if r.status_code == 200:
                data = r.json()
                if data:
                    return data
        except Exception as e:
            print(f"[CIRCL ERROR] {e}")
    return None
