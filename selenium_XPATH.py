from selenium import webdriver
from selenium.webdriver.common.by import By

from selenium_scrap import driver

url = 'https://books.toscrape.com/'

options = webdriver.ChromeOptions()
options.add_argument('--start-maximized')
options.add_argument('--headless')

driver = webdriver.Chrome(options=options)

#Select elements using tag name
#All elements
driver.get(url)
list_name = driver.find_element(By.XPATH,'//li').text
print(list_name)
print(100*'#')
#Select elements using class name
#All elements
driver.get(url)
prices = driver.find_elements(By.XPATH,'//p[@class="price_color"]')
for price in prices:
    print(price.text)
    print('\n')
print(100*'#')

#First element
driver.get(url)
price = driver.find_element(By.XPATH,'//p[@class="price_color"]')
print(f'First element\s price: {price.text}')
print(100*'#')

driver.get(url)
body = driver.find_element(By.XPATH,'//body[@id="default"]')
print(body.text)
print(100*'#')

#Select element using the attributes
driver.get(url)
alert = driver.find_element(By.XPATH,'//div[@role="alert"]')
print(alert.text)
print(100*'#')

#Select element using the text inside of it
driver.get(url)
next_button = driver.find_element(By.XPATH,'//a[text()="next"]')
print(next_button.get_attribute('href'))
print(100*'#')

#Select nested elements
driver.get(url)
img_src = driver.find_element(By.XPATH,'//article[@class="product_pod"]/div/a/img').get_attribute('src')
print(img_src)
print(100*'#')

#Find parent of an element
driver.get(url)
first_book = driver.find_element(By.XPATH,'//article[@class="product_pod"]')
parent_of_first = first_book.find_element(By.XPATH,'./..')
print(parent_of_first.tag_name)
print(100*'#')

#Find sibiling of an element
driver.get(url)
first_book = driver.find_element(By.XPATH,'//article[@class="product_pod"]')
parent_of_first = first_book.find_element(By.XPATH,'./..')
following_sibling  = parent_of_first.find_element(By.XPATH,'./following-sibling::li[1]')
second_book_name = following_sibling.find_element(By.XPATH,'./article/div/a/img').get_attribute('alt')
print(second_book_name)
