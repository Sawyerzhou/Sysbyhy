"""
Directory initialization file for 'env-管理员已登录' environment.
Sets up and tears down a browser instance with admin logged in.
"""
from hytest import INFO, GSTORE
from lib.webui import open_browser, close_browser, mgr_login, mgr_logout


def suite_setup():   
    INFO('管理员登录')
    mgr_login()


def suite_teardown():
    INFO('管理员登出')
    mgr_logout()