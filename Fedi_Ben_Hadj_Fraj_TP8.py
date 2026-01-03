from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import random

# =========================
# CONFIG
# =========================
URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"

def human_pause(a=1.0, b=3.0):
    time.sleep(random.uniform(a, b))

# =========================
# NAVIGATEUR
# =========================
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

wait = WebDriverWait(driver, 10)

# =========================
# NAVIGATION
# =========================
driver.get(URL)
human_pause()

# =========================
# LOGIN (lent et réaliste)
# =========================
username = wait.until(EC.presence_of_element_located((By.ID, "user-name")))
for c in USERNAME:
    username.send_keys(c)
    time.sleep(0.1)

human_pause(0.5, 1.5)

password = driver.find_element(By.ID, "password")
for c in PASSWORD:
    password.send_keys(c)
    time.sleep(0.1)

human_pause()
driver.find_element(By.ID, "login-button").click()

# =========================
# ACTION APRES LOGIN
# =========================
human_pause(2, 4)
wait.until(EC.presence_of_element_located(
    (By.ID, "add-to-cart-sauce-labs-backpack"))
).click()

human_pause(3, 5)

