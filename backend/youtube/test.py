# import sys
# sys.stdout.reconfigre(encoding="utf-8")
# from yt_dlp import YoutubeDL

# def grab(url):
#     ydl_opts = {'extract_flat': True, 'skip_download': True}
#     with YoutubeDL(ydl_opts) as ydl:
#         return ydl.extract_info(url, download=False)

# info_all   = grab("https://www.youtube.com/@PigReviewTruyen")          # tất cả uploads (gồm Shorts)
# # info_vid   = grab("https://www.youtube.com/@handle/videos")   # chỉ tab Videos
# # info_shorts= grab("https://www.youtube.com/@handle/shorts")   # chỉ tab Shorts
# # info_pl    = grab("https://www.youtube.com/@handle/playlists")
# print(info_all)

# import re

# def get_quality_number(quality_str: str) -> int | None:
#     """Extracts 360/480/720/1080/etc. from a string like 'mp4 (1080p)' or 'webm (480p)'."""
#     m = re.search(r'(\d{3,4})(?=p\b)', quality_str)
#     return int(m.group(1)) if m else None

# # Example usage
# print(get_quality_number("mp4 (1080p)"))  # 1080
# print(get_quality_number("webm (480p)"))  # 480

import requests
import json
from bs4 import BeautifulSoup

resp = requests.get("https://koedaily.com/opic-sample-question-kham-pha-249-cau-hoi-opic/")

# rs = set()
# datas = []
# soup = BeautifulSoup(resp.text, "html.parser")
# for tr in soup.find_all('tr'):
#     tds = tr.find_all('td')
#     topic = tds[1].text.strip() 
#     question = tds[2].text.strip()
#     category = tds[3].text.strip()
#     datas.append({
#         "question": question,
#         "topic": topic,
#         "category": category
#     })
    # rs.add(topic)

# datas = []
# soup = BeautifulSoup(resp.text, "html.parser")
# for tr in soup.find_all('tr'):
#     tds = tr.find_all('td')
#     topic = tds[1].text.strip() 
#     question = tds[2].text.strip()
#     category = tds[3].text.strip()
#     rs.add(topic)
#     # rs.add(topic)

# print(rs)



import json


rs = set()
datas = {}
soup = BeautifulSoup(resp.text, "html.parser")
for tr in soup.find_all('tr'):
    tds = tr.find_all('td')
    topic = tds[1].text.strip() 
    question = tds[2].text.strip()
    category = tds[3].text.strip()
    # datas.append({
    #     "question": question,
    #     "topics": [topic],
    #     # "category": category
    # })
    # if topic not in datas:
    #     datas[topic] = []
    if "Travel" in topic or "Vacation" in topic:
        if topic not in datas:
            datas[topic] = []
        datas[topic].append({
            "question": question,
            # "category": category
        })
# print(len(datas))
# print(datas['House'])
# print(json.dumps(datas['House'], indent=4))
print(datas)
# print("\n\n".join([question['question'] for question in datas['Walk']]))
# print([question['question'] for key, question in datas.items() if "Travel" in key])
# print("aaa")
# print("\n\n".join([question['question'] for question in datas['Neighborhood']]))

