
# for different pages myntra doesn't change it's URL so move to flipkart
# Extract data save to the file
    # May there is chance you missed some data to scrap that's why we first save the data then we scrap it

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

query = "laptop"
file = 0

# scrap N no. of pages data
for i in range(1,20): # If range(1,6) means start=1, end=6, excluding 6. loop runs 1 to 5 [1,6) 
    
    counter = 0 
    
    driver.get(f"https://www.flipkart.com/search?q={query}&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off&page={i}")

    elements = driver.find_elements(By.CLASS_NAME,"yKfJKb")

    # Let's check how many elements are found in one page
    print(F"{len(elements)} items found at page {i}")


    for element in elements :
        
        # It not necessary but first 3 files give the data about filter and menubar like mau be due to the class "yKfJKb" is also present there
        # that's why adding this condition
        if counter < 4 :  
            counter += 1
        else :
            data = element.get_attribute("outerHTML")
            with open(f"flipkart-data/{query}_{file}.html","w",encoding="utf-8") as f:
                f.write(data)
                file += 1
        
    # Note : you should have "data" directiory present the open() function can not create directiory if not present. It can only create file if file not present. 
    # If folder is not present then it will give error. 
    
driver.close()

