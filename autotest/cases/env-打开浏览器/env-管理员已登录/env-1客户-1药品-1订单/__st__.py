"""
Directory initialization file for 'env-1客户-1药品-1订单' environment.
Sets up and tears down a browser instance with admin logged in and creates 1 customer, 1 medicine, and 1 order.
"""
from hytest import INFO, GSTORE
from lib.webui import open_browser, close_browser, mgr_login, mgr_logout, add_customer, delete_customer, add_medicine, delete_medicine, add_order, delete_order
from selenium.webdriver.common.by import By
from pageinfo import urlprefix, 主页, 客户管理, 药品管理, 订单管理
from time import sleep

def suite_setup():
    INFO('创建 1客户、1药品、1订单')
   
    
    # Navigate to customer management page
    driver = GSTORE.driver
    driver.get(urlprefix + 客户管理.url)
    
    # Add customer
    customer_name = '南京市中医院'
    customer_phone = '02552270001'
    customer_address = '秦淮区大明路157号'
    added_customer = add_customer(customer_name, customer_phone, customer_address)
    GSTORE.created_customer_name = added_customer
    
    # Navigate to medicine management page
    driver.get(urlprefix + 药品管理.url)
    
    # Add medicine
    medicine_name = '硫糖铝片'
    medicine_code = 'stlp3455667'
    medicine_desc = '用于慢性胃炎及缓解胃酸过多引起的胃痛、胃灼热感（烧心）、反酸。'
    added_medicine = add_medicine(medicine_name, medicine_code, medicine_desc)
    GSTORE.created_medicine_name = added_medicine
    
    # Navigate to order management page
    driver.get(urlprefix + 订单管理.url)
    
    # Add order
    order_name = '南京中医院-硫糖铝片'
    quantity = 5000
    added_order = add_order(order_name, customer_name, medicine_name, quantity)
    GSTORE.created_order_name = added_order
    
    INFO(f'Environment setup complete: created customer {added_customer}, medicine {added_medicine}, and order {added_order}')


def suite_teardown(driver):
    INFO('删除 1客户、1药品、1订单')
    
    # Delete order    
    if hasattr(GSTORE, 'created_order_name'):
        delete_order(GSTORE.created_order_name)
        sleep(2)
    
    # Delete medicine
    if hasattr(GSTORE, 'created_medicine_name'):
        delete_medicine(GSTORE.created_medicine_name)
        sleep(2)
    
    # Delete customer
    if hasattr(GSTORE, 'created_customer_name'):
        delete_customer(GSTORE.created_customer_name)
        sleep(2)
    