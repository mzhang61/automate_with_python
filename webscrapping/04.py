from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()
driver.maximize_window()

driver.get("https://books.toscrape.com/")

wait = WebDriverWait(driver, 10)

books = wait.until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".product_pod"))
)

for book in books[:5]:
    title = book.find_element(By.TAG_NAME, "h3").text
    price = book.find_element(By.CLASS_NAME, "price_color").text
    print(title, "-", price)

driver.quit()