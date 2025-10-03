import time
from typing import Any
from bs4 import BeautifulSoup
import requests
from rich import print

def response_ebay(url:str, use:str=["requests", "selenium"]):
    if use == "requests":
        headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36'}
        response = requests.get(url, headers=headers)
        with open('ebay.html', 'w', encoding='utf-8') as file:
            file.write(response.text)
            file.close()

        soup = BeautifulSoup(response.text, 'html.parser')
        return soup
    
    elif use == "selenium":
        from selenium import webdriver
        from selenium.webdriver.chrome.service import Service
        from selenium.webdriver.chrome.options import Options
        from webdriver_manager.chrome import ChromeDriverManager
        chrome_options = Options()
        # chrome_options.add_argument("--headless=new")
        # chrome_options.add_argument('--no-sandbox')
        # chrome_options.add_argument('--disable-dev-shm-usage')
        # chrome_options.add_argument('start-maximized')
        # chrome_options.add_argument('disable-infobars')
        # chrome_options.add_argument("--disable-extensions")
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
        driver.get(url)
        time.sleep(5)
        with open('ebay.html', 'w', encoding='utf-8') as file:
            file.write(driver.page_source)
            file.close()
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        driver.quit()
        return soup

def parse_ebay(soup: BeautifulSoup):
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
    item_number = None
    item_numb = soup.find_all('div', attrs={'class': 'ux-layout-section ux-layout-section--itemId ux-layout-section--ALIGN-RIGHT'})
    for item in item_numb:
        if "eBay item number"in item.text:
            try:
                ebay_number = item.find('span', class_='ux-textspans ux-textspans--BOLD')
            except:
                pass
    spesification = soup.find('div', class_= 'vim x-about-this-item')
    out_labels = soup.find('div', attrs={'class': 'ux-layout-section-module-evo__container'})
    if out_labels:
        labels = out_labels.find_all('dt', class_='ux-labels-values__labels')
        values = out_labels.find_all('dd', class_='ux-labels-values__values')
    else:
        labels = []
        values = []

    detail.update({
            'item_number': ebay_number.text if ebay_number else 'N/A',
            'spesification': spesification.text.strip() if spesification else 'N/A',
            'labels': [label.text for label in labels]  if labels else [],
            'values': [value.text for value in values] if values else []
    })
            
    return detail
    

def parse_detail_product():
    f = open('ebay.html', 'r', encoding='utf-8')
    soup = BeautifulSoup(f.read(), 'html.parser')

    data = parse_detail(soup)
    print(data)


# def parse_product(soup: BeautifulSoup):
#     products = []
#     contents = soup.find('div', attrs={'id': 'mainContent'})

#     print(contents)


if __name__ == "__main__":
    # response = response_ebay("https://www.ebay.com/itm/127258004689?_skw=fendi+handbags+woman&itmmeta=01K4SA9TBS5F9W0ZPZJJSMNC25&hash=item1da12b0cd1:g:uxkAAeSw~Uhofprj&itmprp=enc%3AAQAKAAAA0FkggFvd1GGDu0w3yXCmi1eCZzlNWidFt7V%2F%2BiW%2BJMDsEnFd6xNLM%2FS7HCWNwdiAPSZhM3hG7VGEEvQPeRDoAKSbTmQaR96kHNQld2pBiIHAt1dL%2Fe7UW2WC8HhWLN8bRR976cWOGrnAObrg26oxLzZcVVQikL6GzYfxFVc7Bp6u2AWk63xytmGKB1Ti0POCokU2FCgvDvDyd8M4tomhMZ0SZwB9QaRnKB17hKiaWaKX495ODa%2FlYv%2FO0NsHAZTLWgNrD7gDc5WngFwXhV6L7%2BY%3D%7Ctkp%3ABlBMUISmp6qmZg&pfm=0",use="selenium") 
    # parse_detail(soup=response)
    # products = parse_product(soup=response)
    # detail =parse_detail(soup=response)
    # print(detail)
    # f = open('ebay.html', 'r', encoding='utf-8', errors='ignore')
    # soup = BeautifulSoup(f.read(),  'html.parser')
    # parse_product(soup)


   parse_detail_product()
         