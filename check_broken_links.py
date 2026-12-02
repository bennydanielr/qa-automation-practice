import requests
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://www.mumbaiindians.com/")
    elements = driver.find_elements(By.TAG_NAME, "a")

    urls = []
    for el in elements:
        href = el.get_attribute("href")
        if href and href.startswith(("http://", "https://")) and href not in urls:
            urls.append(href)

    print("Total unique HTTP/HTTPS links found:", len(urls))
    headers = {"User-Agent": "Mozilla/5.0"}
    broken = []

    for url in urls[:20]:
        try:
            resp = requests.head(url, headers=headers, allow_redirects=True, timeout=8)
            status = resp.status_code
            if status in (403, 405):
                resp = requests.get(url, headers=headers, allow_redirects=True, timeout=8)
                status = resp.status_code
            if status >= 400 and status != 403:
                broken.append((url, status))
                print(f"[BROKEN {status}] {url}")
            else:
                print(f"[OK {status}] {url}")
        except requests.RequestException as err:
            print(f"[ERR] {url} -> {err}")

    print("Broken links count:", len(broken))
finally:
    driver.quit()