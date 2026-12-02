import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    drv = webdriver.Chrome()
    drv.maximize_window()
    yield drv
    drv.quit()


def test_homepage_title_and_content(driver):
    driver.get("https://www.mumbaiindians.com/")
    wait = WebDriverWait(driver, 15)
    body = wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    assert "Mumbai Indians" in driver.title
    assert len(body.text.strip()) > 0


def test_homepage_links_present(driver):
    driver.get("https://www.mumbaiindians.com/")
    links = driver.find_elements(By.TAG_NAME, "a")
    hrefs = [a.get_attribute("href") for a in links if a.get_attribute("href")]
    assert len(hrefs) > 5


def test_mobile_viewport_size():
    chrome_options = Options()
    chrome_options.add_experimental_option(
        "mobileEmulation",
        {
            "deviceMetrics": {"width": 390, "height": 844, "pixelRatio": 3.0},
            "userAgent": (
                "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) "
                "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1"
            ),
        },
    )
    mobile_driver = webdriver.Chrome(options=chrome_options)
    try:
        mobile_driver.get("https://www.mumbaiindians.com/")
        inner_width = mobile_driver.execute_script("return window.innerWidth")
        assert inner_width == 390
    finally:
        mobile_driver.quit()