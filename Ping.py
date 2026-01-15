import requests

url = "https://instareelsave.onrender.com/"

r = requests.get(url, timeout=180)
print("Status:", r.status_code)
