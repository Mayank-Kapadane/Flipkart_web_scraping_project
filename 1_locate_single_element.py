from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get(f"https://www.myntra.com/tshirts-for-men?extra_search_param=isautosuggestentry%3atrue%3a%3aid%3a2297-tshirts-for-men")
elem = driver.find_element(By.CLASS_NAME,"product-base")
# print(elem)

print(elem.get_attribute("outerHTML")) #  same as writting attribute in javascript only syntax is different

time.sleep(2)
driver.close()


"""

# ========================== What methods and properties "elem" have ? ==========================

# It represents a "single DOM node". You can interact with it, You can extract data from it, You can navigate inside it.

## Common methods 
elem.click()            # Click element
elem.send_keys("text")  # Type into input field
elem.clear()            # Clear input field
elem.submit()           # Submit form


### Information / Data Extraction
elem.text                       # Visible text
elem.get_attribute("href")     # Any attribute
elem.get_dom_attribute("id")   # DOM attribute
elem.get_property("value")     # JS property


### Finding Child Elements
elem.find_element(By.ID, "id")
elem.find_elements(By.CLASS_NAME, "class")


### State Checking
elem.is_displayed()    # Visible or not
elem.is_enabled()      # Enabled or disabled
elem.is_selected()     # For checkbox/radio


### location and size
elem.location          # {'x': ..., 'y': ...}
elem.size              # {'width': ..., 'height': ...}
elem.rect              # Combined info

### Screenshot
elem.screenshot("img.png")
elem.screenshot_as_png


## Attribute
elem.tag_name          # e.g., 'div', 'a'
elem.text              # Visible text
elem.id                # Internal Selenium ID (not HTML id)
elem.parent            # WebDriver instance

## Advance / Less Commmon
elem.value_of_css_property("color")
elem.get_attribute("outerHTML")
elem.get_attribute("innerHTML")


"""