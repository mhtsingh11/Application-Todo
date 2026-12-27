# Selenium example: pip install -e ".[selenium]"
from selenium import webdriver
from screencompare import assert_screenshot

driver = webdriver.Chrome()
try:
    driver.set_window_size(1280, 800)
    driver.get("https://example.com")
    # First run only: add update_baseline=True to record the baseline
    assert_screenshot("baselines/home.png", driver, name="home")
finally:
    driver.quit()
