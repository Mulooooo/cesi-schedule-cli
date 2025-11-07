from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os, time, json
from cliHandler import *

def cookieScrapper(username, password):
    options = Options()
    driver = webdriver.Firefox(options=options)

    try:
        driver.get(f"https://wayf.cesi.fr/login?client_name=ClientIdpViaCesiFr&needs_client_redirection=true&UserName={username}")

        wait = WebDriverWait(driver, 5) 

        password_input = wait.until(
        EC.presence_of_element_located((By.ID, "passwordInput"))
        )
        submit_button = wait.until(
            EC.element_to_be_clickable((By.ID, "submitButton"))
        )

        password_input = driver.find_element(By.ID, "passwordInput")
        password_input.send_keys(password)

        submit_button = driver.find_element(By.ID, "submitButton")
        submit_button.click()

        time.sleep(1)
        driver.get("https://ent.cesi.fr/")
        element = wait.until(
        EC.presence_of_element_located((By.XPATH, "//h2[text()='Emploi du temps']"))
        )

        cookies = driver.get_cookies()
    finally:
        driver.quit()
    return cookies

def save_cookies(cookies, file):
    with open(file, "w") as f:
        json.dump(cookies, f)

def load_cookies(file):
    if not os.path.exists(file):
        return None
    with open(file, "r") as f:
        return json.load(f)