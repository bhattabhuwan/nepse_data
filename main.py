from fastapi import FastAPI
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup

app = FastAPI(title="NEPSE")

@app.get("/nepse_all")
def nepse_all():
    options = Options()
    options.headless = True
    driver = webdriver.Chrome(options=options)

    driver.get("https://merolagani.com/LatestMarket.aspx")

    try:
        # Wait up to 15 seconds for the index element to load
        index_element = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.ID, "ctl00_ContentPlaceHolder1_lblIndexValue"))
        )
        turnover_element = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.ID, "ctl00_ContentPlaceHolder1_lblTotalTurnover"))
        )

        index = index_element.text.strip()
        turnover = turnover_element.text.strip()

    except Exception as e:
        index = None
        turnover = None
        print("Error:", e)
    finally:
        driver.quit()

    return {"index": index, "total_turnover": turnover}
