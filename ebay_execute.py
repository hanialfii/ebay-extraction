import os

from new_ebay import *
from bs4 import BeautifulSoup

def get_product_detail(url: str):
    # responses = response(url)

    f = open(os.path.join("ebay.html"), "r", encoding='utf-8')
    soup = BeautifulSoup(f.read(), "html.parser")

    contents = parse_detail(soup)
    return contents
