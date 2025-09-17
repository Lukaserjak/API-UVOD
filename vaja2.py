import requests


baseURL = "https://api.myip.com"



klic = requests.get(baseURL)
js = klic.json()

ip = js.get("ip")

print(f"Tvoj ip je: {ip}")
