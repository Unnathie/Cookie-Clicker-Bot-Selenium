from selenium import webdriver
from selenium.webdriver.common.by import By
import time

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)

driver.get("https://ozh.github.io/cookieclicker/")
cookie = driver.find_element(By.CSS_SELECTOR, "#bigCookie")


timeout = time.time() + 60*5   # Run for 5 minutes
iteration = 0
while True:
    # Click cookie multiple times per loop
    for _ in range(10):

        cookie.click()

    # Re-fetch products each loop
    products = driver.find_elements(By.CSS_SELECTOR, "div[id^='product']")

    best_item = None
    for product in reversed(products):  # Start from most expensive
        if "enabled" in product.get_attribute("class"):
            best_item = product
            break

    if best_item:
        # Store id BEFORE clicking to avoid stale reference
        item_id = best_item.get_attribute("id")
        driver.find_element(By.ID, item_id).click()

    iteration += 1
    if iteration > 1000 or time.time() > timeout:
        break

