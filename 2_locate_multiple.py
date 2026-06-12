from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get(f"https://www.myntra.com/tshirts-for-men?extra_search_param=isautosuggestentry%3atrue%3a%3aid%3a2297-tshirts-for-men")
elements = driver.find_elements(By.CLASS_NAME,"product-base")

# Let's check how many elements are found their
print(F"{len(elements)} items found ")                  # List of Selenium Web Object 

for element in elements :
    # print(element)        # return Selenium WebObject's Object Id.
    print(element.text)

# time.sleep(2)
driver.close()

