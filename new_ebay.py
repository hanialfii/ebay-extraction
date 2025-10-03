import httpx
import requests

from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

def response(url: str, use: str = ['requests', 'httpx', 'selenium']) -> BeautifulSoup:
    if use == 'requests':
        response = requests.get(url)
        soup: BeautifulSoup = BeautifulSoup(response.text, "html.parser")
        return soup
    elif use == 'httpx':
        response = httpx.get(url)
        soup: BeautifulSoup = BeautifulSoup(response.text, "html.parser")
        return soup
    elif use == 'selenium':
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))   
        driver.get(url)
        
        f = open("ebay.html", "w")
        f.write(driver.page_source)
        f.close()

        soup: BeautifulSoup = BeautifulSoup(driver.page_source, "html.parser")
        return soup

def parse(soup: BeautifulSoup):
    results=[]
    content = soup.find_all('li', class_='s-card s-card--vertical')
    print(soup.prettify())
    for item in content:
        title = item.find('span', class_='su-styled-text primary default')
        price = item.find('span', class_='su-styled-text primary bold large-1 s-card__price')
        link = item.find('a', class_='su-link')['href']
        data_dict ={
                'title': title.text if title else 'N/A',
                'price': price.text if price else 'N/A',
                'link': link if link else 'N/A'
        } 
        results.append(data_dict)
        print(results)
    return results
    
def parse_detail(soup: BeautifulSoup):
    detail = {}
    contents = soup.find('div', attrs={'class': 'tabs__content'})
    ebay_item_number = contents.find('span', attrs={'class': 'ux-textspans ux-textspans--BOLD'}),
    keys = contents.find('div', attrs={'class': 'vim d-vi-evo-region'}).find_all('dt', attrs={'class':'ux-labels-values__labels'}),
    # values = contents.find('div', attrs={'class': 'vim d-vi-evo-region'}).find_all('dd', attrs= {'class':'ux-labels-values__values'})
    print(type(ebay_item_number))
    for x in ebay_item_number:
        print(x.text)

    detail.update({
        'ebay_item_number': ebay_item_number.text if ebay_item_number else 'N/A',
        'keys': [key.text for key in keys] if keys else [],  
        #  'values': [value.text for value in values] if values else []
    })
    print(detail)
    return detail

def reports(data: list):
    pass