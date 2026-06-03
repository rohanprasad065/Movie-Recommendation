import requests

url = "https://api.themoviedb.org/3/movie/550?api_key=f1ef7af240255c39e0b4699b3044dd22&language=en-US"
headers = {"User-Agent": "Mozilla/5.0"}  # mimic browser
try:
    r = requests.get(url, headers=headers, timeout=10)
    print(r.status_code)
    print(r.json())
except Exception as e:
    print("Error:", e)
