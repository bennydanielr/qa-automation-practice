import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://www.mumbaiindians.com/")
    time.sleep(3)

    # Scroll to help trigger lazy-loaded images
    driver.execute_script("window.scrollTo(0, 1000);")
    time.sleep(2)

    images = driver.find_elements(By.TAG_NAME, "img")
    print(f"Total <img> elements found: {len(images)}")

    loaded = 0
    broken = []

    for idx, img in enumerate(images, start=1):
        src = img.get_attribute("src") or img.get_attribute("data-src") or "<no src>"
        natural_width = img.get_attribute("naturalWidth")

        if not natural_width or natural_width == "0":
            broken.append((idx, src))
            print(f"[BROKEN IMG #{idx}] naturalWidth={natural_width} | src={src[:80]}")
        else:
            loaded += 1

    print(f"Loaded images: {loaded} | Broken/unloaded images: {len(broken)}")
finally:
    driver.quit()