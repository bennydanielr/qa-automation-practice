import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://www.mumbaiindians.com/")
    time.sleep(2)

    # Set mobile viewport size (390x844)
    driver.set_window_size(390, 844)
    time.sleep(2)

    viewport = driver.get_window_size()
    print(f"Viewport size: {viewport['width']}x{viewport['height']}")

    scroll_w = driver.execute_script("return document.documentElement.scrollWidth")
    client_w = driver.execute_script("return document.documentElement.clientWidth")
    print(f"document scrollWidth={scroll_w}, clientWidth={client_w}")

    menu_buttons = driver.find_elements(
        By.XPATH,
        "//button[contains(@class,'menu') or contains(@class,'hamburger') or contains(@aria-label,'menu') or contains(@aria-label,'Menu')]"
    )
    visible_menus = [btn for btn in menu_buttons if btn.is_displayed()]
    print("Visible mobile menu buttons found:", len(visible_menus))

    if visible_menus:
        visible_menus[0].click()
        time.sleep(1)
        print("Clicked mobile menu button.")

    driver.save_screenshot("mobile_390x844.png")
    print("Saved screenshot: mobile_390x844.png")
finally:
    driver.quit()