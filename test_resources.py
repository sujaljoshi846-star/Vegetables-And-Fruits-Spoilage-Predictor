import requests

resources = [
    "http://127.0.0.1:5000/",
    "http://127.0.0.1:5000/static/styles.css",
    "http://127.0.0.1:5000/static/script.js",
    "http://127.0.0.1:5000/ping"
]

for url in resources:
    try:
        response = requests.get(url)
        status = "OK" if response.status_code == 200 else f"ERROR {response.status_code}"
        print(f"[{status}] {url}")
        if response.status_code >= 400:
            print(f"  Error: {response.text[:200]}")
    except Exception as e:
        print(f"[FAILED] {url} - {e}")
