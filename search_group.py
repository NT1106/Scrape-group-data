from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


def search_in_group(driver, group_url, keyword):

    # mở group
    driver.get(group_url)

    wait = WebDriverWait(driver, 20)

    # =========================
    # 1. click nút tìm kiếm trong group
    # =========================
    search_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//div[@aria-label='Tìm kiếm trong nhóm này']")
        )
    )

    search_button.click()

    time.sleep(2)

    # =========================
    # 2. tìm ô nhập keyword
    # =========================
    search_box = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//input[@placeholder='Tìm kiếm trong nhóm này']")
        )
    )

    # =========================
    # 3. nhập keyword
    # =========================
    search_box.clear()
    search_box.send_keys(keyword)

    time.sleep(1)

    search_box.send_keys(Keys.ENTER)

    # =========================
    # 4. chờ kết quả load
    # =========================
    time.sleep(5)