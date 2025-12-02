from playwright.sync_api import sync_playwright
import requests

def get_cookies_from_fsmvid():
    # Khởi tạo Playwright
    with sync_playwright() as p:
        # Mở trình duyệt headless
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Điều hướng đến trang fsmvid.com
        page.goto("https://fsmvid.com")

        # Lấy cookies từ trang
        cookies = page.context.cookies()

        # Đóng trình duyệt sau khi lấy cookies
        browser.close()

        # Trả về cookies
        return cookies

def send_request_with_cookies(cookies):
    url = "https://fsmvid.com/api/proxy"
    payload = {"url": "https://youtu.be/vMjLlmV3GnI?si=I9V7Pa7-jthNXylz", "platform": "youtube", "isHomepage": True}

    # Chuyển đổi cookies thành dạng dictionary có thể sử dụng trong requests
    cookies_dict = {cookie['name']: cookie['value'] for cookie in cookies}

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

    # Gửi POST request với cookies
    response = requests.post(url, json=payload, cookies=cookies_dict, headers=headers)

    # Kiểm tra xem request có thành công hay không
    response.raise_for_status()

    # Trả về nội dung response
    return response.json()

# Lấy cookies từ fsmvid.com
cookies = get_cookies_from_fsmvid()

# Gửi request tới API với cookies đã lấy
response_data = send_request_with_cookies(cookies)

# In kết quả
print(response_data)
