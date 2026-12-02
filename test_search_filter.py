import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://www.mumbaiindians.com/")
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

    # Click search icon/button first if one exists
    search_triggers = driver.find_elements(
        By.XPATH,
        "//button[contains(@aria-label,'search') or contains(@aria-label,'Search') or contains(@class,'search')]"
    )
    for btn in search_triggers:
        if btn.is_displayed():
            btn.click()
            time.sleep(1)
            break

    # Find visible search input field
    search_inputs = driver.find_elements(
        By.XPATH,
        "//input[@type='search' or contains(@placeholder,'Search') or contains(@placeholder,'search') or contains(@name,'search')]"
    )
    visible_inputs = [inp for inp in search_inputs if inp.is_displayed()]

    if visible_inputs:
        box = visible_inputs[0]
        query = "Rohit"
        box.clear()
        box.send_keys(query)
        box.send_keys(Keys.RETURN)
        time.sleep(3)

        body_text = driver.find_element(By.TAG_NAME, "body").text
        print("URL after search:", driver.current_url)
        print(f"'{query}' found in page content:", query.lower() in body_text.lower())
    else:
        print("No visible search input found on the page.")
finally:
    driver.quit()