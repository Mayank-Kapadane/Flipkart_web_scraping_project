# Getting started code from selenium officia site.

# This code basically Go to the python documentation and checking the title is "Python" or not

# actual code
"""
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get("http://www.python.org")
assert "Python" in driver.title
elem = driver.find_element(By.NAME, "q")
elem.clear()
elem.send_keys("pycon")
elem.send_keys(Keys.RETURN)
assert "No results found." not in driver.page_source
driver.close()
"""

# Modified code
# because it immediately open browser and done it's work we're not able to see it (Oh! man how fast it is 🙂😃😀😍😊 )
# also we change the driver : firefox --> chrome

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

# =============== other modules ===============
# webdriver.support : Waits, Conditional waits
# action_chains : drag and drop
# webdriver.chrome.service : set path to driver
# options : such as "--headless"
# Exceptions


import time

driver = webdriver.Chrome()
driver.get("http://www.python.org") # send get request

assert "Python" in driver.title
# it is python keyword. If the condition is true then do thing, But if the condition is False then give error. 

elem = driver.find_element(By.NAME, "q") # target element using it's name attribute
elem = driver.find_element('name', "q") # same as above. By.NAME is constant that resolve to 'name'
elem.clear()
elem.send_keys("pycon")     # write text in input field
elem.send_keys(Keys.RETURN) # press "Enter" 

# print(driver.page_source) # It is "view page source"

# Using the driver i will target an element and send the key on that element.  


assert "No results found." not in driver.page_source # Condition True doesn't ghive error

# add sleep
time.sleep(6)


driver.close()


# It open the browser for new user Unnamed (Guest account )
# Means it'll not gonna use your currently logged account which is great (history not saved)
# In documentation the code is explained very well

""" Quick overview 

from selenium.webdriver.common.keys import Key : is used for keyboard keys
from selenium.webdriver.common.by import By : is used for finding element by name, id, class, etc ..

"""