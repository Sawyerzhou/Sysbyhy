"""
Directory initialization file for 'env-5客户-5药品-5订单' environment.
Sets up and tears down a browser instance with admin logged in and creates 5 customers, 5 medicines, and 5 orders.
"""
from hytest import INFO, GSTORE
from lib.webui import open_browser, close_browser, mgr_login, mgr_logout, add_customer, delete_customer, add_medicine, delete_medicine, add_order, delete_order
from selenium.webdriver.common.by import By
from pageinfo import urlprefix, 主页, 客户管理, 药品管理, 订单管理
from time import sleep

def suite_setup():
    INFO('创建 5客户、5药品、5订单')
       
    # Lists to store created items for teardown
    created_customers = []
    created_medicines = []
    created_orders = []
    
    # Navigate to customer management page
    driver = GSTORE.driver
    driver.get(urlprefix + 客户管理.url)
    
    # Add 5 customers
    for i in range(1, 6):
        customer_name = f'南京市中医院-{i}'
        customer_phone = f'0255227000{i}'
        customer_address = '秦淮区大明路157号'
        added_customer = add_customer(customer_name, customer_phone, customer_address)
        created_customers.append(added_customer)
    
    # Navigate to medicine management page
    driver.get(urlprefix + 药品管理.url)
    
    # Add 5 medicines
    for i in range(1, 6):
        medicine_name = f'硫糖铝片-{i}'
        medicine_code = f'stlp345566{i}'
        medicine_desc = '用于慢性胃炎及缓解胃酸过多引起的胃痛'
        added_medicine = add_medicine(medicine_name, medicine_code, medicine_desc)
        created_medicines.append(added_medicine)
    
    # Navigate to order management page
    driver.get(urlprefix + 订单管理.url)
    
    # Add 5 orders
    for i in range(1, 6):
        order_name = f'南京中医院-硫糖铝片-{i}'
        customer_name = f'南京市中医院-{i}'
        medicine_name = f'硫糖铝片-{i}'
        quantity = 5000
        added_order = add_order(order_name, customer_name, medicine_name, quantity)
        created_orders.append(added_order)
    
    # Store created items in GSTORE for teardown
    GSTORE.created_customers = created_customers
    GSTORE.created_medicines = created_medicines
    GSTORE.created_orders = created_orders
    
    sleep(2)

def suite_teardown(driver):
    INFO('删除 5客户、5药品、5订单')
    
    # Delete orders
    driver.get(urlprefix + 订单管理.url)
    if hasattr(GSTORE, 'created_orders'):
        for order_name in GSTORE.created_orders:
            delete_order(order_name)
            sleep(1)
    
    # Delete medicines
    driver.get(urlprefix + 药品管理.url)
    if hasattr(GSTORE, 'created_medicines'):
        for medicine_name in GSTORE.created_medicines:
            delete_medicine(medicine_name)
            sleep(1)
    
    # Delete customers
    driver.get(urlprefix + 客户管理.url)
    if hasattr(GSTORE, 'created_customers'):
        for customer_name in GSTORE.created_customers:
            delete_customer(customer_name)
            sleep(1)
    