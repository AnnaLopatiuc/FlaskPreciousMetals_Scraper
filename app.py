
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium_stealth import stealth

from scraper_class import preciousMetalsUpdate

from flask import Flask, render_template
chrome_driver_path = ChromeDriverManager().install()
service = Service(chrome_driver_path)
options = Options()
# options.add_argument('--disable-images')
# options.add_argument('--blink-settings=imagesEnabled=false')
options.add_argument('--headless=new')
# options.add_argument("--headless") 
# options.add_argument('--headless')  
options.add_argument('--disable-blink-features=AutomationControlled')
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)

driver = webdriver.Chrome(service=service,options=options)
driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

stealth(
#ant-table-container
driver,

    user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",

    languages=["en-US", "en"],

    vendor="Google Inc.",

    platform="Win32",

    webgl_vendor="Intel Inc.",  

    renderer="Intel Iris OpenGL Engine",

    fix_hairline=True,

)


scrape_precious_metal_obj = preciousMetalsUpdate(driver)
app = Flask(__name__)
@app.route('/')
def index():
    prices = scrape_precious_metal_obj.get_metal_prices()
    print(prices)
    return render_template('index.html', prices=prices)
 
 
if __name__ == '__main__':
    app.run()
