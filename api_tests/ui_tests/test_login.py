---

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


BASE_URL = "https://practicetestautomation.com/practice-test-login"


def test_valid_login(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "username").send_keys("student")
    driver.find_element(By.ID, "password").send_keys("Password123")
    driver.find_element(By.ID, "submit").click()
    wait = WebDriverWait(driver, 10)
    success = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "post-title")))
    assert success.is_displayed(), "Login success message not displayed"


def test_invalid_username(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "username").send_keys("wronguser")
    driver.find_element(By.ID, "password").send_keys("Password123")
    driver.find_element(By.ID, "submit").click()
    error = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "error"))
    )
    assert "Your username is invalid" in error.text


def test_invalid_password(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "username").send_keys("student")
    driver.find_element(By.ID, "password").send_keys("wrongpassword")
    driver.find_element(By.ID, "submit").click()
    error = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "error"))
    )
    assert "Your password is invalid" in error.text


def test_empty_username(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "password").send_keys("Password123")
    driver.find_element(By.ID, "submit").click()
    error = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "error"))
    )
    assert error.is_displayed(), "Error message should appear for empty username"


def test_empty_password(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "username").send_keys("student")
    driver.find_element(By.ID, "submit").click()
    error = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "error"))
    )
    assert error.is_displayed(), "Error message should appear for empty password"


def test_page_title(driver):
    driver.get(BASE_URL)
    assert "Login" in driver.title, "Page title should contain Login"

---
