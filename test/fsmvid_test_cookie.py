import requests
import sys
sys.stdout.reconfigure(encoding="utf-8")

def fetch_fsmvid_data(cookie: str) -> dict:
    """Fetch data from fsmvid.com using a custom cookie.

    Args:
        cookie: The raw Cookie header value to send with the request.
    Returns:
        The parsed JSON response from the server.
    """
    url = "https://fsmvid.com/api/proxy"
    headers = {
        "Accept": "*/*",
        "Accept-Encoding": "gzip, deflate, br, zstd",
        "Accept-Language": "en-US,en;q=0.5",
        "Cache-Control": "no-cache",
        "Connection": "keep-alive",
        "Content-Type": "application/json",
        "Origin": "https://fsmvid.com",
        "Pragma": "no-cache",
        "Referer": "https://fsmvid.com/",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:146.0) Gecko/20100101 Firefox/146.0",
        "Cookie": cookie,
    }
    headers = {
    'authority': 'fsmvid.com',
    'method': 'POST',
    'path': '/api/proxy',
    'scheme': 'https',
    'accept': '*/*',
    'accept-encoding': 'gzip, deflate, br, zstd',
    'accept-language': 'en-US,en;q=0.9',
    'content-length': '139',
    'content-type': 'application/json',
    'cookie': '_ga=GA1.1.1435235524.1764621718; __gads=ID=202c03e01044bb6b:T=1764621718:RT=1764621718:S=ALNI_Mbj8f-7FJdqLgrB182ntZEDQ5E2KQ; __gpi=UID=000011c07c131d43:T=1764621718:RT=1764621718:S=ALNI_Mbux-uZRsW2A7oBUzp05bzmr-FvJw; __eoi=ID=bb1d072b609630f8:T=1764621718:RT=1764621718:S=AA-AfjaihIGJCkGCzZw5L6aQviGY; FCOEC=%5B%5B%5B28%2C%22%5Bnull%2C%5Bnull%2C1%2C%5B1764621720%2C468022000%5D%2C0%5D%5D%22%5D%5D%5D; FCCDCF=%5Bnull%2Cnull%2Cnull%2Cnull%2Cnull%2Cnull%2C%5B%5B32%2C%22%5B%5C%2295503064-c4df-455e-a246-82bfe24c3806%5C%22%2C%5B1764621718%2C674000000%5D%5D%22%5D%5D%5D; FCNEC=%5B%5B%22AKsRol9gLXkGXfa9mBv8tdAqWpImO67Pvq8ySuto09w4z0BMFrQ1s633Ss8hSnJYSYr6O_ZPC-YUuLVIU6Jjh4sY8gI__kxhHBdoQiMvJCmCT_tbRevMyG-Slp_OCUnrH9B5BDMFFiNOSZHe76ndXI06TKhZejS2dA%3D%3D%22%5D%5D; cfzs_google-analytics_v4=%7B%22ybJd_pageviewCounter%22%3A%7B%22v%22%3A%223%22%7D%7D; cfz_google-analytics_v4=%7B%22ybJd_engagementDuration%22%3A%7B%22v%22%3A%220%22%2C%22e%22%3A1796159520640%7D%2C%22ybJd_engagementStart%22%3A%7B%22v%22%3A%221764623520640%22%2C%22e%22%3A1796159520640%7D%2C%22ybJd_counter%22%3A%7B%22v%22%3A%226%22%2C%22e%22%3A1796159520640%7D%2C%22ybJd_ga4sid%22%3A%7B%22v%22%3A%221524272822%22%2C%22e%22%3A1764625320640%7D%2C%22ybJd_session_counter%22%3A%7B%22v%22%3A%221%22%2C%22e%22%3A1796159520640%7D%2C%22ybJd_ga4%22%3A%7B%22v%22%3A%22f2c9a5e2-f2c3-4adc-9ce2-cb009911e125%22%2C%22e%22%3A1796159520640%7D%2C%22ybJd_let%22%3A%7B%22v%22%3A%221764623520640%22%2C%22e%22%3A1796159520640%7D%7D; _ga_0YWLSNQ3NK=GS2.1.s1764623523$o2$g0$t1764623523$j60$l0$h0',
    'origin': 'https://fsmvid.com',
    'priority': 'u=1, i',
    'referer': 'https://fsmvid.com/',
    'sec-ch-ua': '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
}
    # Example payload – adjust as needed for your use‑case
    payload = {"url":"https://youtu.be/vMjLlmV3GnI?si=I9V7Pa7-jthNXylz","platform":"youtube","isHomepage":True}
    response = requests.post(url, json=payload, headers=headers, timeout=10)

    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    # Example usage: replace the string below with your actual cookie value.
    example_cookie = "_ga=GA1.1.1435235524.1764621718; __gads=ID=202c03e01044bb6b:T=1764621718:RT=1764621718:S=ALNI_Mbj8f-7FJdqLgrB182ntZEDQ5E2KQ; __gpi=UID=000011c07c131d43:T=1764621718:RT=1764621718:S=ALNI_Mbux-uZRsW2A7oBUzp05bzmr-FvJw; __eoi=ID=bb1d072b609630f8:T=1764621718:RT=1764621718:S=AA-AfjaihIGJCkGCzZw5L6aQviGY; FCOEC=%5B%5B%5B28%2C%22%5Bnull%2C%5Bnull%2C1%2C%5B1764621720%2C468022000%5D%2C0%5D%5D%22%5D%5D%5D; FCCDCF=%5Bnull%2Cnull%2Cnull%2Cnull%2Cnull%2Cnull%2C%5B%5B32%2C%22%5B%5C%2295503064-c4df-455e-a246-82bfe24c3806%5C%22%2C%5B1764621718%2C674000000%5D%5D%22%5D%5D%5D; FCNEC=%5B%5B%22AKsRol9gLXkGXfa9mBv8tdAqWpImO67Pvq8ySuto09w4z0BMFrQ1s633Ss8hSnJYSYr6O_ZPC-YUuLVIU6Jjh4sY8gI__kxhHBdoQiMvJCmCT_tbRevMyG-Slp_OCUnrH9B5BDMFFiNOSZHe76ndXI06TKhZejS2dA%3D%3D%22%5D%5D; cfzs_google-analytics_v4=%7B%22ybJd_pageviewCounter%22%3A%7B%22v%22%3A%223%22%7D%7D; cfz_google-analytics_v4=%7B%22ybJd_engagementDuration%22%3A%7B%22v%22%3A%220%22%2C%22e%22%3A1796159520640%7D%2C%22ybJd_engagementStart%22%3A%7B%22v%22%3A%221764623520640%22%2C%22e%22%3A1796159520640%7D%2C%22ybJd_counter%22%3A%7B%22v%22%3A%226%22%2C%22e%22%3A1796159520640%7D%2C%22ybJd_ga4sid%22%3A%7B%22v%22%3A%221524272822%22%2C%22e%22%3A1764625320640%7D%2C%22ybJd_session_counter%22%3A%7B%22v%22%3A%221%22%2C%22e%22%3A1796159520640%7D%2C%22ybJd_ga4%22%3A%7B%22v%22%3A%22f2c9a5e2-f2c3-4adc-9ce2-cb009911e125%22%2C%22e%22%3A1796159520640%7D%2C%22ybJd_let%22%3A%7B%22v%22%3A%221764623520640%22%2C%22e%22%3A1796159520640%7D%7D; _ga_0YWLSNQ3NK=GS2.1.s1764623523$o2$g0$t1764623523$j60$l0$h0"
    data = fetch_fsmvid_data(example_cookie)
    print(data)



# import requests
# import json

# def get_headers(url, timeout=10):
#     """
#     Trả về dict chứa:
#       - final_url: URL sau redirect (nếu có)
#       - status_code: HTTP status code
#       - request_headers: headers thực tế đã gửi
#       - response_headers: headers nhận về từ server
#       - history: danh sách status code của các redirect (nếu có)
#     """
#     session = requests.Session()

#     # giả lập browser basic để giảm khả năng bị chặn
#     headers = {
#         "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#                        "AppleWebKit/537.36 (KHTML, like Gecko) "
#                        "Chrome/120.0.0.0 Safari/537.36"),
#         "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
#         "Accept-Language": "en-US,en;q=0.9",
#         "Accept-Encoding": "gzip, deflate, br",
#         # thêm header khác nếu cần
#     }

#     try:
#         resp = session.get(url, headers=headers, timeout=timeout, allow_redirects=True)
#         result = {
#             "final_url": resp.url,
#             "status_code": resp.status_code,
#             "request_headers": dict(resp.request.headers),
#             "response_headers": dict(resp.headers),
#             "history": [r.status_code for r in resp.history]
#         }
#         return result
#     except requests.RequestException as e:
#         return {"error": str(e)}

# if __name__ == "__main__":
#     url = "https://fsmvid.com/cdn-cgi/zaraz/s.js?z=JTdCJTIyZXhlY3V0ZWQlMjIlM0ElNUIlNUQlMkMlMjJ0JTIyJTNBJTIyRlNNVklEJTIwJTdDJTIwRnJlZSUyMFNvY2lhbCUyME1lZGlhJTIwVmlkZW8lMjBEb3dubG9hZGVyJTIyJTJDJTIyeCUyMiUzQTAuNDQzMjgzMzk0NDQzNzYyMyUyQyUyMnclMjIlM0ExOTIwJTJDJTIyaCUyMiUzQTEwODAlMkMlMjJqJTIyJTNBNDIyJTJDJTIyZSUyMiUzQTExNzYlMkMlMjJsJTIyJTNBJTIyaHR0cHMlM0ElMkYlMkZmc212aWQuY29tJTJGJTIyJTJDJTIyciUyMiUzQSUyMiUyMiUyQyUyMmslMjIlM0EyNCUyQyUyMm4lMjIlM0ElMjJVVEYtOCUyMiUyQyUyMm8lMjIlM0EtNDIwJTJDJTIycSUyMiUzQSU1QiU1RCU3RA=="#"https://www.tiktok.com/@liz_110730/video/7570751070809492767"
#     out = get_headers(url)
#     print(json.dumps(out, indent=2, ensure_ascii=False))




# import requests

# # Tạo session để giữ cookie
# session = requests.Session()

# # Header "giả dạng" browser (có thể thay đổi cho đơn giản nhưng đây là bản giống trong log)
# common_headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
#                   "(KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
#     "Accept-Language": "en-US,en;q=0.9",
# }

# # 1. Request đầu tiên: GET https://fsmvid.com/
# headers_main = {
#     **common_headers,
#     "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,"
#               "image/avif,image/webp,image/apng,*/*;q=0.8,"
#               "application/signed-exchange;v=b3;q=0.7",
# }

# resp_main = session.get("https://fsmvid.com/", headers=headers_main)
# print("Step 1 status:", resp_main.status_code)

# # (Có thể check tạm thời cookie sau step 1)
# print("Cookies after step 1:", session.cookies.get_dict())

# # 2. Request tới zaraz/s.js – đây là request trong log có Set-Cookie
# zaraz_url = (
#     "https://fsmvid.com/cdn-cgi/zaraz/s.js?"
#     "z=JTdCJTIyZXhlY3V0ZWQlMjIlM0ElNUIlNUQlMkMlMjJ0JTIyJTNBJTIyRlNNVklEJTIwJTdDJTIwRnJlZSUyMFNvY2lhbCUyME1lZGlhJTIwVmlkZW8lMjBEb3dubG9hZGVyJTIyJTJDJTIyeCUyMiUzQTAuNDQzMjgzMzk0NDQzNzYyMyUyQyUyMnclMjIlM0ExOTIwJTJDJTIyaCUyMiUzQTEwODAlMkMlMjJqJTIyJTNBNDIyJTJDJTIyZSUyMiUzQTExNzYlMkMlMjJsJTIyJTNBJTIyaHR0cHMlM0ElMkYlMkZmc212aWQuY29tJTJGJTIyJTJDJTIyciUyMiUzQSUyMiUyMiUyQyUyMmslMjIlM0EyNCUyQyUyMm4lMjIlM0ElMjJVVEYtOCUyMiUyQyUyMm8lMjIlM0EtNDIwJTJDJTIycSUyMiUzQSU1QiU1RCU3RA=="
# )

# headers_zaraz = {
#     **common_headers,
#     "Accept": "text/javascript, application/javascript, */*;q=0.1",
#     "Referer": "https://fsmvid.com/",
#     "Origin": "https://fsmvid.com",
# }

# resp_zaraz = session.get(zaraz_url, headers=headers_zaraz)
# print("Step 2 status:", resp_zaraz.status_code)

# # 3. Xem cookie sau khi gọi zaraz/s.js
# print("Cookies after zaraz:", session.cookies.get_dict())
# url = "https://fsmvid.com/api/proxy"
# payload = {"url":"https://youtu.be/vMjLlmV3GnI?si=I9V7Pa7-jthNXylz","platform":"youtube","isHomepage":True}
# response = session.post(url, json=payload)
# response.raise_for_status()
# print(response.json())
# # # Từ giờ, mọi request tới https://fsmvid.com/ bằng `session` sẽ tự gửi kèm các cookie này
# # test_resp = session.get("https://fsmvid.com/", headers=headers_main)
# # print("Test status:", test_resp.status_code)
