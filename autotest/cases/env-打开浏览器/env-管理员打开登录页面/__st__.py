"""
Directory initialization file for 'env-管理员打开登录页面' environment.
Sets up and tears down a browser instance and navigates to the login page.
"""
from hytest import INFO, GSTORE
from lib.webui import open_browser, close_browser
from pageinfo import urlprefix, 登录页面


def suite_setup():
    INFO('打开登录页面')
    
    # Navigate to login page
    driver = GSTORE.driver
    driver.get(urlprefix + 登录页面.url)


def suite_teardown():
    pass