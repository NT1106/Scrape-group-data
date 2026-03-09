from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from login import login_facebook
from search_group import search_in_group
from get_post_links import get_post_links
from get_post_content import get_post_content

import time


# =========================
# INPUT
# =========================

group_url = input("Nhập link group: ")
keyword = input("Từ khóa tìm: ")
limit = int(input("Số post muốn lấy: "))

email = input("Email Facebook: ")
password = input("Password: ")


# =========================
# SELENIUM
# =========================

options = Options()
options.add_argument("--disable-notifications")

driver = webdriver.Chrome(options=options)


# =========================
# LOGIN
# =========================

login_facebook(driver, email, password)


# =========================
# SEARCH TRONG GROUP
# =========================

search_in_group(driver, group_url, keyword)


# =========================
# LẤY LINK POST
# =========================

post_links = get_post_links(driver, limit)

print("\nDanh sách post:")

for p in post_links:
    print(p)


# =========================
# LẤY NỘI DUNG
# =========================

for i, link in enumerate(post_links):

    print("\n==========================")
    print("POST", i + 1)

    driver.get(link)

    time.sleep(5)

    content = get_post_content(driver,link)

    print(content)


input("\nEnter để thoát")

driver.quit()