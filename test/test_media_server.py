import requests


resp = requests.post("http://127.0.0.1:8000/download", json={"url": "https://www.youtube.com/watch?v=hNhQoVwXJCc&list=RD5xlNfz4hSBw&index=6", "platform": "youtube"})

print(resp.json())

