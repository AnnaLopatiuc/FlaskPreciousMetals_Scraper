from bs4 import BeautifulSoup
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import re

from selenium.webdriver.common.by import By
class preciousMetalsUpdate():
    def __init__(self,driver):
        self.driver = driver
        self.url = "https://www.kitco.com/price/precious-metals"
        
    def get_metal_prices(self):
        timeout = 20
        metal_info_dict=  {}

                
        self.driver.get(self.url)
        wait = WebDriverWait(self.driver, timeout)

        wait.until(lambda d:
            len(d.find_elements(By.CSS_SELECTOR, '[class*="TickerOverlay_pricePill"]')) >= 5
            and
            len(d.find_elements(By.CSS_SELECTOR, '[class*="BidAskGridMobile_"]')) >= 5
        )
        button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button.fc-button.fc-cta-consent.fc-primary-button')))
        button.click()

        page = self.driver.page_source
        soup = BeautifulSoup(page, 'html.parser')
        listify = soup.find('ul', class_=re.compile(r'BidAskGridMobile_listify'))
        spans = listify.find_all('span', class_=re.compile(r'TickerOverlay_pricePill'))

        metals_names = listify.find_all('a', class_=re.compile(r'BidAskGridMobile_'))
        seen = set()
        spans = [span.text for span in spans if span.text not in seen and "%" not in span.text and not seen.add(span.text)]      
        print(spans)
        print(metals_names)
        for metal_index in range(len(metals_names)):
            print(metals_names[metal_index].text)
            metal_info_dict[metals_names[metal_index].text] = spans[metal_index]
        return metal_info_dict
