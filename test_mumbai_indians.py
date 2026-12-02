import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

try:
    # 1. Open Mumbai Indians official website
    driver.get("https://www.mumbaiindians.com/")
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

    print("Home Page Title:", driver.title)
    print("Current URL:", driver.current_url)
    assert "Mumbai Indians" in driver.title, "Title did not contain Mumbai Indians!"

    # 2. Dismiss cookie/notification popup if one appears
    for btn_text in ["Accept", "Got it", "Allow", "Close"]:
        try:
            popup_btn = driver.find_element(
                By.XPATH, f"//button[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{btn_text.lower()}')]"
            )
            if popup_btn.is_displayed():
                popup_btn.click()
                time.sleep(1)
                break
        except Exception:
            pass

    # 3. Verify main navigation links are present on the page
    links = driver.find_elements(By.TAG_NAME, "a")
    visible_link_texts = [a.text.strip() for a in links if a.text.strip()]
    print("Total visible links found:", len(visible_link_texts))
    print("Sample menu/page links:", visible_link_texts[:12])

    # 4. Try navigating to a major section (e.g., Squad / Players / News)
    target_keywords = ["Squad", "Players", "News", "Fixtures", "Videos"]
    navigated = False

    for keyword in target_keywords:
        try:
            nav_link = wait.until(
                EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, keyword))
            )
            print(f"Clicking navigation link: {nav_link.text.strip()}")
            driver.execute_script("arguments[0].click();", nav_link)
            time.sleep(3)
            print("Navigated Page Title:", driver.title)
            print("Navigated URL:", driver.current_url)
            navigated = True
            break
        except Exception:
            continue

    assert navigated, "Could not click any primary navigation section!"

    # 5. Scroll down to test lazy-loaded images/cards and capture a screenshot
    driver.execute_script("window.scrollTo(0, 800);")
    time.sleep(2)
    driver.save_screenshot("mumbai_indians_test.png")
    print("Screenshot saved as mumbai_indians_test.png in project folder!")

finally:
    driver.quit()