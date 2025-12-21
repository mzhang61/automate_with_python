from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()
driver.get("https://books.toscrape.com/")

wait = WebDriverWait(driver, 10)

for page in range(3):
    print(f"\n--- Page {page + 1} ---")

    books = wait.until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".product_pod"))
    )

    for book in books[:3]:
        print(book.find_element(By.TAG_NAME, "h3").text)

    # 点击 next
    next_btn = driver.find_elements(By.CSS_SELECTOR, ".next a")
    if next_btn:
        next_btn[0].click()
    else:
        break

driver.quit()