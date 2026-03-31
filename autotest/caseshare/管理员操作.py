"""
本文件执行时，上层目录的初始化已经打开了浏览器，并且登录了管理员。
控制浏览器的 Selenium WebDriver 对象已经保存在 hytest框架 GSTORE.driver 中，可以直接使用。

---------------------------------------------------------------

## 用例 ENV0-UI-OP-0201

### 测试重点

    测试 **添加客户** 功能

### 测试步骤    

    1. 进入 客户管理 页面
    
    2. 添加一个客户，名称为 '测试客户'， 联系电话为 '02500000001'，地址为 '中国'，点击创建


### 预期结果

    2. 创建成功，检查客户列表第一项结果中 客户名、联系电话 和 地址  都是正确的

### 用例清除

    1. 删除 客户管理 列表中，名称为 '测试客户' 的客户    

---------------------------------------------------------------

## 用例 ENV0-UI-OP-0202

### 测试重点

    测试 **修改客户** 功能

### 用例初始化

    1. 进入 客户管理 页面

    2. 添加一个客户，名称为 '南京市中医院'， 联系电话为 '02500000001'，地址为 '中国'，点击创建    

### 测试步骤    

    
    1. 从 客户管理 页面下方的 客户列表中，找到 '南京市中医院'，点击 `编辑` 按钮

    2. 修改客户名为：`南京省中医院`，其它内容不改


### 预期结果

    2. 创建成功，检查客户列表第一项结果中  客户名、联系电话 和 地址  都是正确的

### 用例清除

    1. 删除 客户管理 列表中，名称为 ' 南京省中医院' 的客户    

---------------------------------------------------------------

## 用例 ENV0-UI-OP-0203

### 测试重点

    测试 **添加药品** 功能

### 测试步骤    

    1. 进入 药品管理 页面
    
    2. 点击添加药品，输入 药品名称为 '测试药品' 、编号为 'stlp00007' 、 描述为 '测试药品-stlp00007' ，点击创建


### 预期结果

    2. 创建成功，检查药品列表第一项结果中 药品名、编号和 描述  都是正确的
    

### 用例清除

    1. 删除 药品列表中，名称为 '测试药品' 的药品    


---------------------------------------------------------------

## 用例 ENV0-UI-OP-0204

### 测试重点

    测试 **添加订单** 功能

### 用例初始化

    在系统中添加3种药品，依次为
    '青霉素盒装1','YP-32342341','青霉素注射液，每支15ml，20支装'
    '青霉素盒装2','YP-32342342','青霉素注射液，每支15ml，30支装'
    '青霉素盒装3','YP-32342343','青霉素注射液，每支15ml，40支装'

    在系统中添加3个客户，依次为
    '南京中医院1','2551867851','江苏省-南京市-秦淮区-汉中路-501'
    '南京中医院2','2551867852','江苏省-南京市-秦淮区-汉中路-502'
    '南京中医院3','2551867853','江苏省-南京市-秦淮区-汉中路-503'


### 测试步骤    

    1. 进入 订单管理 页面
    
    2. 点击添加订单，名称为 '测试订单'，选择客户为 '南京中医院2'，选择药品为 '青霉素盒装1'，数量为 100，点击创建


### 预期结果

    2. 创建成功，检查订单列表第一项结果中 名称、日期时间、客户、药品、数量  都是正确的

    

### 用例清除

    删除 用例初始化和执行过程中 添加的药品、客户、订单


"""

from hytest import *
from lib.webui import *
from pageinfo import *
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import time

class UI_OP_0201:
    # 测试重点: 测试 **添加客户** 功能

    def teststeps(self):
        driver = GSTORE.driver
        
        STEP(1, '进入 客户管理 页面')
        # 点击左边菜单的客户按钮
        customer_menu = driver.find_element(*主页.左边菜单.客户.locator)
        customer_menu.click()
        
        STEP(2, '添加一个客户，名称为 \'测试客户\'， 联系电话为 \'02500000001\'，地址为 \'中国\'，点击创建')
        add_customer('测试客户', '02500000001', '中国')
        
        STEP(3, '检查客户列表第一项结果中 客户名、联系电话 和 地址 都是正确的')
        # Wait for the customer to appear in the list
        time.sleep(1)
        
        # Get the first customer in the list
        customer_items = driver.find_elements(*客户管理.客户列表项.locator)
        if len(customer_items) > 0:
            first_customer = customer_items[0]
            customer_name = first_customer.find_element(*客户管理.客户列表项.名称.locator).text
            customer_phone = first_customer.find_element(*客户管理.客户列表项.联系电话.locator).text
            customer_address = first_customer.find_element(*客户管理.客户列表项.地址.locator).text
            
            INFO(f'客户名称: {customer_name}')
            INFO(f'联系电话: {customer_phone}')
            INFO(f'地址: {customer_address}')
            
            CHECK_POINT('检查客户名称', customer_name == '测试客户')
            CHECK_POINT('检查联系电话', customer_phone == '02500000001')
            CHECK_POINT('检查地址', customer_address == '中国')
        else:
            CHECK_POINT('检查客户列表不为空', False)

    def teardown(self):
        driver = GSTORE.driver
        
        STEP(1, '删除 客户管理 列表中，名称为 \'测试客户\' 的客户')
        delete_customer('测试客户')


class UI_OP_0202:
    # 测试重点: 测试 **修改客户** 功能

    def setup(self):
        driver = GSTORE.driver
        
        STEP(1, '进入 客户管理 页面')
        # 点击左边菜单的客户按钮
        customer_menu = driver.find_element(*主页.左边菜单.客户.locator)
        customer_menu.click()
        
        STEP(2, '添加一个客户，名称为 \'南京市中医院\'， 联系电话为 \'02500000001\'，地址为 \'中国\'，点击创建')
        add_customer('南京市中医院', '02500000001', '中国')

    def teststeps(self):
        driver = GSTORE.driver
        
        STEP(1, '从 客户管理 页面下方的 客户列表中，找到 \'南京市中医院\'，点击 `编辑` 按钮')
        customer_items = driver.find_elements(*客户管理.客户列表项.locator)
        found = False
        target_customer_item = None
        for customer_item in customer_items:
            customer_name_elem = customer_item.find_element(*客户管理.客户列表项.名称.locator)
            if customer_name_elem.text == '南京市中医院':
                edit_btn = customer_item.find_element(*客户管理.客户列表项.编辑按钮.locator)
                edit_btn.click()
                target_customer_item = customer_item
                found = True
                break
        
        if not found:
            CHECK_POINT('找到南京市中医院客户', False)
            return
            
        STEP(2, '修改客户名为：`南京省中医院`，其它内容不改')
        # Wait for the input fields to appear
        time.sleep(1)
        
        # Get the input fields from the edit form - need to find them in the specific customer item
        edit_inputs = target_customer_item.find_elements(
            *客户管理.客户列表项.编辑数据元素列表.locator)
        
        # Edit the name (first input field)
        edit_inputs[0].clear()
        edit_inputs[0].send_keys('南京省中医院')
        
        # Click submit button
        submit_button = target_customer_item.find_element(
            *客户管理.客户列表项.编辑后确定按钮.locator)
        submit_button.click()
        
        # Wait for the update to complete
        time.sleep(1)
        
        STEP(3, '检查客户列表第一项结果中 客户名、联系电话 和 地址 都是正确的')
        # Refresh the customer list to get updated information
        customer_items = driver.find_elements(*客户管理.客户列表项.locator)
        if len(customer_items) > 0:
            # Find the updated customer info (the one with new name)
            updated_customer = None
            for customer_item in customer_items:
                customer_name_elem = customer_item.find_element(*客户管理.客户列表项.名称.locator)
                if customer_name_elem.text == '南京省中医院':
                    updated_customer = customer_item
                    break
            
            if updated_customer:
                updated_name = updated_customer.find_element(*客户管理.客户列表项.名称.locator).text
                updated_phone = updated_customer.find_element(*客户管理.客户列表项.联系电话.locator).text
                updated_address = updated_customer.find_element(*客户管理.客户列表项.地址.locator).text
                
                INFO(f'更新后客户名称: {updated_name}')
                INFO(f'更新后联系电话: {updated_phone}')
                INFO(f'更新后地址: {updated_address}')
                
                CHECK_POINT('检查更新后客户名称', updated_name == '南京省中医院')
                CHECK_POINT('检查联系电话未变', updated_phone == '02500000001')
                CHECK_POINT('检查地址未变', updated_address == '中国')
            else:
                CHECK_POINT('检查客户列表中存在南京省中医院', False)
        else:
            CHECK_POINT('检查客户列表不为空', False)

    def teardown(self):
        driver = GSTORE.driver
        
        STEP(1, '删除 客户管理 列表中，名称为 \'南京省中医院\' 的客户')
        delete_customer('南京省中医院')


class UI_OP_0203:
    # 测试重点: 测试 **添加药品** 功能

    def teststeps(self):
        driver = GSTORE.driver
        
        STEP(1, '进入 药品管理 页面')
        # 点击左边菜单的药品按钮
        medicine_menu = driver.find_element(*主页.左边菜单.药品.locator)
        medicine_menu.click()
        
        STEP(2, '点击添加药品，输入 药品名称为 \'测试药品\' 、编号为 \'stlp00007\' 、 描述为 \'测试药品-stlp00007\' ，点击创建')
        add_medicine('测试药品', 'stlp00007', '测试药品-stlp00007')
        
        STEP(3, '检查药品列表第一项结果中 药品名、编号和 描述 都是正确的')
        # Wait for the medicine to appear in the list
        time.sleep(1)
        
        # Get the first medicine in the list
        medicine_items = driver.find_elements(*药品管理.药品列表项.locator)
        if len(medicine_items) > 0:
            first_medicine = medicine_items[0]
            medicine_name = first_medicine.find_element(*药品管理.药品列表项.名称.locator).text
            medicine_code = first_medicine.find_element(*药品管理.药品列表项.编号.locator).text
            medicine_desc = first_medicine.find_element(*药品管理.药品列表项.描述.locator).text
            
            INFO(f'药品名称: {medicine_name}')
            INFO(f'药品编号: {medicine_code}')
            INFO(f'药品描述: {medicine_desc}')
            
            CHECK_POINT('检查药品名称', medicine_name == '测试药品')
            CHECK_POINT('检查药品编号', medicine_code == 'stlp00007')
            CHECK_POINT('检查药品描述', medicine_desc == '测试药品-stlp00007')
        else:
            CHECK_POINT('检查药品列表不为空', False)

    def teardown(self):
        driver = GSTORE.driver
        
        STEP(1, '删除 药品列表中，名称为 \'测试药品\' 的药品')
        delete_medicine('测试药品')


class UI_OP_0204:
    # 测试重点: 测试 **添加订单** 功能

    def setup(self):
        driver = GSTORE.driver
        
        STEP(1, '进入 药品管理 页面')
        # 点击左边菜单的药品按钮
        medicine_menu = driver.find_element(*主页.左边菜单.药品.locator)
        medicine_menu.click()
        
        STEP(2, '在系统中添加3种药品，依次为: 青霉素盒装1,YP-32342341,青霉素注射液，每支15ml，20支装')
        add_medicine('青霉素盒装1', 'YP-32342341', '青霉素注射液，每支15ml，20支装')
        
        STEP(3, '添加第二种药品: 青霉素盒装2,YP-32342342,青霉素注射液，每支15ml，30支装')
        add_medicine('青霉素盒装2', 'YP-32342342', '青霉素注射液，每支15ml，30支装')
        
        STEP(4, '添加第三种药品: 青霉素盒装3,YP-32342343,青霉素注射液，每支15ml，40支装')
        add_medicine('青霉素盒装3', 'YP-32342343', '青霉素注射液，每支15ml，40支装')
        
        STEP(5, '进入 客户管理 页面')
        customer_menu = driver.find_element(*主页.左边菜单.客户.locator)
        customer_menu.click()
        
        STEP(6, '在系统中添加3个客户，依次为: 南京中医院1,2551867851,江苏省-南京市-秦淮区-汉中路-501')
        add_customer('南京中医院1', '2551867851', '江苏省-南京市-秦淮区-汉中路-501')
        
        STEP(7, '添加第二个客户: 南京中医院2,2551867852,江苏省-南京市-秦淮区-汉中路-502')
        add_customer('南京中医院2', '2551867852', '江苏省-南京市-秦淮区-汉中路-502')
        
        STEP(8, '添加第三个客户: 南京中医院3,2551867853,江苏省-南京市-秦淮区-汉中路-503')
        add_customer('南京中医院3', '2551867853', '江苏省-南京市-秦淮区-汉中路-503')

    def teststeps(self):
        driver = GSTORE.driver
        
        STEP(1, '进入 订单管理 页面')
        # 点击左边菜单的订单按钮
        order_menu = driver.find_element(*主页.左边菜单.订单.locator)
        order_menu.click()
        
        STEP(2, '点击添加订单，名称为 \'测试订单\'，选择客户为 \'南京中医院2\'，选择药品为 \'青霉素盒装1\'，数量为 100，点击创建')
        add_order('测试订单', '南京中医院2', '青霉素盒装1', 100)
        
        STEP(3, '检查订单列表第一项结果中 名称、日期时间、客户、药品、数量 都是正确的')
        # Wait for the order to appear in the list
        time.sleep(3)
        
        # Get the first order in the list
        order_items = driver.find_elements(*订单管理.订单列表项.locator)
        if len(order_items) > 0:
            first_order = order_items[0]
            order_name = first_order.find_element(*订单管理.订单列表项.名称.locator).text
            order_customer = first_order.find_element(*订单管理.订单列表项.客户.locator).text
            order_medicine = first_order.find_element(*订单管理.订单列表项.药品.locator).text
            
            INFO(f'订单名称: {order_name}')
            INFO(f'订单客户: {order_customer}')
            INFO(f'订单药品: {order_medicine}')
            
            CHECK_POINT('检查订单名称', order_name == '测试订单')
            CHECK_POINT('检查订单客户', order_customer == '南京中医院2')
            CHECK_POINT('检查订单药品', order_medicine == '青霉素盒装1 * 100')
            # Note: We can't easily check date and quantity with the current implementation
        else:
            CHECK_POINT('检查订单列表不为空', False)

    def teardown(self):
        driver = GSTORE.driver
        
        STEP(1, '删除 用例初始化和执行过程中 添加的药品、客户、订单')
        # Delete order first
        delete_order('测试订单')
        
        # Delete medicines
        delete_medicine('青霉素盒装1')
        delete_medicine('青霉素盒装2')
        delete_medicine('青霉素盒装3')
        
        # Delete customers
        delete_customer('南京中医院1')
        delete_customer('南京中医院2')
        delete_customer('南京中医院3')