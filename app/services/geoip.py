import requests

def get_geolocation(ip):
    """
    Gets geolocation info for IP using ip-api.com
    """
    try:
        r = requests.get(f"http://ip-api.com/json/{ip}", timeout=15)
        if r.status_code == 200:
            geo = r.json()
            return (
                geo.get("country", ""),
                geo.get("regionName", ""),
                geo.get("city", ""),
                geo.get("lat", 0),
                geo.get("lon", 0),
            )
    except Exception as e:
        print(f"[GEOIP ERROR] {e}")
    return "", "", "", 0, 0
