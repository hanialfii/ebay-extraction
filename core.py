from ebay_execute import get_product_detail
def run():
    detail = get_product_detail("ebay.html")

    # detail = get_product_detail(url='https://www.ebay.com/itm/127258004689?_skw=fendi+handbags+woman&itmmeta=01K4SA9TBS5F9W0ZPZJJSMNC25&hash=item1da12b0cd1:g:uxkAAeSw~Uhofprj&itmprp=enc%3AAQAKAAAA0FkggFvd1GGDu0w3yXCmi1eCZzlNWidFt7V%2F%2BiW%2BJMDsEnFd6xNLM%2FS7HCWNwdiAPSZhM3hG7VGEEvQPeRDoAKSbTmQaR96kHNQld2pBiIHAt1dL%2Fe7UW2WC8HhWLN8bRR976cWOGrnAObrg26oxLzZcVVQikL6GzYfxFVc7Bp6u2AWk63xytmGKB1Ti0POCokU2FCgvDvDyd8M4tomhMZ0SZwB9QaRnKB17hKiaWaKX495ODa%2FlYv%2FO0NsHAZTLWgNrD7gDc5WngFwXhV6L7%2BY%3D%7Ctkp%3ABlBMUISmp6qmZg&pfm=0')
if __name__ == "__main__":
    run()