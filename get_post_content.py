from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import re


def get_post_content(driver, post_url):

    wait = WebDriverWait(driver, 20)

    # =====================
    # 1. lấy POST_ID
    # =====================
    match = re.search(r'/posts/(\d+)', post_url)

    if not match:
        return ""

    post_id = match.group(1)

    try:

        # =====================
        # 2. tìm article đúng post
        # =====================
        article = wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    f"//div[@role='article'][.//a[contains(@href,'/posts/{post_id}')]]"
                )
            )
        )

        time.sleep(2)

        # =====================
        # 3. click "Xem thêm"
        # =====================
        try:
            see_more = article.find_element(
                By.XPATH,
                ".//div[text()='Xem thêm']"
            )

            driver.execute_script(
                "arguments[0].click();",
                see_more
            )

            time.sleep(1)

        except:
            pass

        # =====================
        # 4. lấy nội dung
        # =====================
        elements = article.find_elements(
            By.XPATH,
            ".//div[@dir='auto']"
        )

        for e in elements:

            text = e.text.strip()

            if len(text) > 30:
                return text

    except:
        pass

    return ""