"""
Directory initialization file for 'env-打开浏览器' environment.
Sets up and tears down a browser instance.
"""
from hytest import INFO, GSTORE
from lib.webui import open_browser, close_browser


def suite_setup():
    INFO('打开浏览器')
    open_browser()
    import time
    time.sleep(3)


def suite_teardown():
    INFO('关闭浏览器')
    close_browser()