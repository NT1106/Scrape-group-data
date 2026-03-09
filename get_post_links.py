from selenium.webdriver.common.by import By
import time


def get_post_links(driver, limit):

    post_links = set()

    while len(post_links) < limit:

        articles = driver.find_elements(
            By.XPATH,
            "//div[@role='article']"
        )

        for article in articles:

            try:
                link = article.find_element(
                    By.XPATH,
                    ".//a[contains(@href,'/posts/')]"
                ).get_attribute("href")

                post_links.add(link)

                if len(post_links) >= limit:
                    break

            except:
                continue

        # scroll để load thêm post
        driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
        )

        time.sleep(3)

    return list(post_links)