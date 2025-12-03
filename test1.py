from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)

# Option 1: Raw string
driver.get(r"C:\Users\HP\OneDrive\Desktop\task\index.html")


