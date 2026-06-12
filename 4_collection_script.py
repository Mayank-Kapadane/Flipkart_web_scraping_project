# For each page we scrap each laptop data in seprate html file
# Now we write "collection script" that helps to collect the data

# Example : Name,price,etc.. from Html file
# for that we can use selenium but here we use beautifulSoup

# to get the html files we use os module
# Previously we save the html files. So that in next 3-6 months even if the data i changed on site. If required we can take the data from the saved html file.


from bs4 import BeautifulSoup
import os
import pandas as pd

# list out data files inside data folder
# print(os.listdir("data"))

data = {
    "Name" : [],
    "RAM" : [],
    "OS" : [],
    "Storage" : [],
    "Display" : [],
    "Price" : [],
    "Warranty" : [],
}


for file in os.listdir("data"):
    
    
    try : 
        with open(f"data/{file}",encoding="utf-8") as f:
            html_doc = f.read()
        soup = BeautifulSoup(html_doc, "html.parser")
        
        # t = soup.find(class_="G4BRas").find("li")
        # title = t.get_text()
        
        p = soup.find(class_ = "Nx9bqj _4b5DiR" )
        price = p.get_text()
        
        bulk = soup.find(class_="G4BRas")
        content = bulk.find_all("li")
        
        title = content[0].get_text()
        ram = content[1].get_text()
        os_ = content[2].get_text()
        storge = content[3].get_text()
        display = content[4].get_text()
        warranty = content[5].get_text()
        
        
        max_price = soup.find(class_="yRaY8j").get_text()
        discount = soup.find(class_="UkUFwK").get_text()
        
        # print(title,price,ram,storge,display,warranty,os_)
        # print(max_price,discount)
        
        
        # Add data to dictionary
        
        data["Name"].append(title)
        data["RAM"].append(ram)
        data["OS"].append(os_)
        data["Storage"].append(storge)
        data["Display"].append(display)
        data["Price"].append(price)
        data["Warranty"].append(warranty)
        
    except : 
        continue
    # To avoid error and program crash. use try..catch
    
    
    
    # break  # Run loop for 1 iteration and check



# do by your self



df = pd.DataFrame(data)
df.to_csv("data.csv")
print(df)