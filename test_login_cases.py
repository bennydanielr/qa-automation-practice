import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    drv = webdriver.Chrome()
    drv.maximize_window()
    yield drv
    drv.quit()


def _login(driver, username, password):
    driver.get("https://www.saucedemo.com/")
    wait = WebDriverWait(driver, 10)
    u_box = wait.until(EC.visibility_of_element_located((By.ID, "user-name")))
    p_box = driver.find_element(By.ID, "password")
    u_box.clear()
    p_box.clear()
    if username != "":
        u_box.send_keys(username)
    if password != "":
        p_box.send_keys(password)
    driver.find_element(By.ID, "login-button").click()


def test_tc01_positive_valid_login(driver):
    _login(driver, "standard_user", "secret_sauce")
    assert "inventory.html" in driver.current_url


def test_tc02_negative_wrong_password(driver):
    _login(driver, "standard_user", "wrong_password_123")
    err = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert "do not match" in err.lower()


def test_tc03_negative_blank_username(driver):
    _login(driver, "", "secret_sauce")
    err = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert "username is required" in err.lower()


def test_tc04_boundary_long_input(driver):
    long_text = "a" * 150
    _login(driver, long_text, long_text)
    err = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert len(err.strip()) > 0