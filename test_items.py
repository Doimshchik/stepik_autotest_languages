import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

def test_checking_for_div_elements(browser,request):
    browser.get("https://demoqa.com/")
    browser.implicitly_wait(5)
    divEl = browser.find_element(By.CSS_SELECTOR,".category-cards a")
    assert divEl is not None