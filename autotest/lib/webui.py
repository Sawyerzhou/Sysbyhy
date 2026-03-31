"""
Selenium web interface functions for hytest framework
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from hytest import INFO, GSTORE
from pageinfo import urlprefix


def open_browser():
    """
    Open a browser instance and save the driver to GSTORE
    """
    from pageinfo import urlprefix
    
    # Create a new Edge browser instance
    driver = webdriver.Edge()
    # Set implicit wait
    driver.implicitly_wait(10)
    
    # Save the driver to GSTORE for later use
    GSTORE.driver = driver
    
    INFO('Browser opened successfully')
    
    return driver


def close_browser():
    """
    Close the browser instance
    """
    if hasattr(GSTORE, 'driver'):
        GSTORE.driver.quit()
        INFO('Browser closed successfully')


def mgr_login(username='byhy', password='88888888'):
    """
    Login with manager credentials
    """
    from pageinfo import 登录页面, urlprefix
    
    driver = GSTORE.driver
    
    # Navigate to login page
    driver.get(urlprefix + 登录页面.url)
    
    # Enter username
    username_input = driver.find_element(*登录页面.用户名输入框.locator)
    username_input.clear()
    username_input.send_keys(username)
    
    # Enter password
    password_input = driver.find_element(*登录页面.密码输入框.locator)
    password_input.clear()
    password_input.send_keys(password)
    
    # Click login button
    login_button = driver.find_element(*登录页面.登录按钮.locator)
    login_button.click()
    
    # Wait for page to load
    time.sleep(1)
    
    INFO('Manager login successful')
    
    return driver


def mgr_logout():
    """
    Logout from manager account
    """
    from pageinfo import 主页
    
    driver = GSTORE.driver
    
    # Click on user menu
    user_menu = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(主页.导航栏.用户信息.locator)
    )
    user_menu.click()
    
    # Click logout button
    logout_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(主页.导航栏.用户信息.退出登录按钮.locator)
    )
    logout_button.click()
    
    INFO('Manager logout successful')


def add_customer(name, phone, address):
    """
    Add a customer using the web UI
    """
    from pageinfo import 客户管理, 添加数据按钮, 确定提交按钮
    
    driver = GSTORE.driver
    
    # Click add data button
    add_button = driver.find_element(*添加数据按钮.locator)
    add_button.click()
    
    # Wait for form to appear
    time.sleep(1)
    
    # Find the input fields and fill them
    form_elements = driver.find_elements(*客户管理.添加数据元素列表.locator)
    
    # Fill customer name
    form_elements[0].clear()
    form_elements[0].send_keys(name)
    
    # Fill phone number
    form_elements[1].clear()
    form_elements[1].send_keys(phone)
    
    # Fill address
    form_elements[2].clear()
    form_elements[2].send_keys(address)
    
    # Click submit button
    submit_button = driver.find_element(*确定提交按钮.locator)
    submit_button.click()
    
    # Wait for the operation to complete
    time.sleep(1)
    
    INFO(f'Customer {name} added successfully')
    
    return name


def delete_customer(name):
    """
    Delete a customer using the web UI
    """
    from pageinfo import 客户管理
    
    driver = GSTORE.driver
    driver.get(urlprefix + 客户管理.url)
    
    # Find the customer in the list and delete it
    customers = driver.find_elements(*客户管理.客户列表项.locator)
    
    for customer in customers:
        customer_name_element = customer.find_element(*客户管理.客户列表项.名称.locator)
        if customer_name_element.text.strip() == name:
            delete_button = customer.find_element(*客户管理.客户列表项.删除按钮.locator)
            delete_button.click()
            
            # Confirm the deletion (assuming alert appears)
            alert = driver.switch_to.alert
            alert.accept()
            
            INFO(f'Customer {name} deleted successfully')
            return True

    INFO(f'Customer {name} not found for deletion')
    return False


def add_medicine(name, code, desc):
    """
    Add a medicine using the web UI
    """
    from pageinfo import 药品管理, 添加数据按钮, 确定提交按钮
    
    driver = GSTORE.driver
    
    # Click add data button
    add_button = driver.find_element(*添加数据按钮.locator)
    add_button.click()
    
    # Wait for form to appear
    time.sleep(1)
    
    # Find the input fields and fill them
    form_elements = driver.find_elements(*药品管理.添加数据元素列表.locator)
    
    # Fill medicine name
    form_elements[0].clear()
    form_elements[0].send_keys(name)
    
    # Fill medicine code
    form_elements[1].clear()
    form_elements[1].send_keys(code)
    
    # Fill description
    form_elements[2].clear()
    form_elements[2].send_keys(desc)
    
    # Click submit button
    submit_button = driver.find_element(*确定提交按钮.locator)
    submit_button.click()
    
    # Wait for the operation to complete
    time.sleep(1)
    
    INFO(f'Medicine {name} added successfully')
    
    return name


def delete_medicine(name):
    """
    Delete a medicine using the web UI
    """
    from pageinfo import 药品管理
    
    driver = GSTORE.driver
    driver.get(urlprefix + 药品管理.url)
    
    # Find the medicine in the list and delete it
    medicines = driver.find_elements(*药品管理.药品列表项.locator)
    
    for medicine in medicines:
        medicine_name_element = medicine.find_element(*药品管理.药品列表项.名称.locator)
        if medicine_name_element.text.strip() == name:
            delete_button = medicine.find_element(*药品管理.药品列表项.删除按钮.locator)
            delete_button.click()
            
            # Confirm the deletion (assuming alert appears)
            alert = driver.switch_to.alert
            alert.accept()
            
            INFO(f'Medicine {name} deleted successfully')
            return True

    INFO(f'Medicine {name} not found for deletion')
    return False


def add_order(name, customer_name, medicine_name, quantity):
    """
    Add an order using the web UI
    """
    from pageinfo import 订单管理, 添加数据按钮, 确定提交按钮
    
    driver = GSTORE.driver
    
    # Click add data button
    add_button = driver.find_element(*添加数据按钮.locator)
    add_button.click()
    
    # Wait for form to appear
    time.sleep(2)
    
    # Find the input fields and fill them
    form_elements = driver.find_elements(*订单管理.添加数据元素列表.locator)
    
    # Fill order name
    form_elements[0].clear()
    form_elements[0].send_keys(name)
    
    # Fill customer name in search box
    form_elements[1].clear()
    form_elements[1].send_keys(customer_name)
    
    # Select customer from dropdown
    customer_select = driver.find_element(*订单管理.添加数据元素列表.客户选择框.locator)
    customer_dropdown = Select(customer_select)
    
    # Wait a bit for the options to populate
    time.sleep(1)
    
    # Select the customer by visible text
    customer_dropdown.select_by_visible_text(customer_name)
    
    # Fill medicine name in search box
    form_elements[2].clear()
    form_elements[2].send_keys(medicine_name)
    
    # Select medicine from dropdown
    medicine_select = driver.find_element(*订单管理.添加数据元素列表.药品选择框.locator)
    medicine_dropdown = Select(medicine_select)
    
    # Wait a bit for the options to populate
    time.sleep(1)
    
    # Select the medicine by visible text
    medicine_dropdown.select_by_visible_text(medicine_name)
    
    # Fill quantity
    quantity_input = driver.find_element(*订单管理.添加数据元素列表.药品数量输入框1.locator)
    quantity_input.clear()
    quantity_input.send_keys(str(quantity))
    
    # Click submit button
    submit_button = driver.find_element(*确定提交按钮.locator)
    submit_button.click()
    
    # Wait for the operation to complete
    time.sleep(1)
    
    INFO(f'Order {name} added successfully')
    
    return name


def delete_order(name):
    """
    Delete an order using the web UI
    """
    from pageinfo import 订单管理
    
    driver = GSTORE.driver
    driver.get(urlprefix + 订单管理.url)
    
    # Find the order in the list and delete it
    orders = driver.find_elements(*订单管理.订单列表项.locator)
    
    for order in orders:
        order_name_element = order.find_element(*订单管理.订单列表项.名称.locator)
        if order_name_element.text.strip() == name:
            delete_button = order.find_element(*订单管理.订单列表项.删除按钮.locator)
            delete_button.click()
            
            # Confirm the deletion (assuming alert appears)
            alert = driver.switch_to.alert
            alert.accept()
            
            INFO(f'Order {name} deleted successfully')
            return True

    INFO(f'Order {name} not found for deletion')
    return False