from selenium.webdriver.common.by import By
import time


def login_facebook(driver, email, password):

    driver.get("https://www.facebook.com")

    time.sleep(3)

    driver.find_element(By.NAME, "email").send_keys(email)
    time.sleep(4)
    driver.find_element(By.NAME, "pass").send_keys(password)
    time.sleep(5)
    driver.find_element(By.NAME, "pass").submit()

    time.sleep(6)