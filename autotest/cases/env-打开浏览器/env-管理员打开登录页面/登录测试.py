from hytest import *
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from lib.webui import mgr_logout
from pageinfo import 登录页面, urlprefix
import time


"""

## 用例 UI-LOGIN-0001

### 测试重点

不输入账号，只输入密码登录   

### 测试步骤    

1. 不输入管理员账号
输入密码 88888888 

2. 点击 登录

### 预期结果

2. 弹出提示 信息为：`请输入用户名`




## 用例 UI-LOGIN-0002

### 测试重点

不输入密码，只输入账号登录   

### 测试步骤    

1. 输入管理员账号 byhy
不输入密码

2. 点击 登录

### 预期结果

2. 弹出提示 信息为：`请输入密码`




## 用例 UI-LOGIN-0003


### 测试重点

错误的账号登录 

### 测试步骤    

1. 输入不存在的管理员账号 byh
和正确的密码88888888

2. 点击 登录

### 预期结果

2. 弹出提示 信息为：`登录失败 : 用户名或者密码错误`




## 用例 UI-LOGIN-0004

### 测试重点

密码少1个字符 

### 测试步骤    

1. 输入正确的管理员账号
错误的密码8888888

2. 点击 登录

### 预期结果

2. 弹出提示 信息为：`登录失败 : 用户名或者密码错误`



## 用例 UI-LOGIN-0005

### 测试重点

密码多1个字符 

### 测试步骤    

1. 输入正确的管理员账号
错误的密码888888888

2. 点击 登录

### 预期结果

2. 弹出提示 信息为：`登录失败 : 用户名或者密码错误`
"""

class 登录测试_不成功:
    """
    使用数据驱动实现5个登录测试用例
    """

    ddt_cases = [
        {
            'name': 'UI-LOGIN-0001 - 不输入账号，只输入密码登录',
            'para': [None, '88888888', '请输入用户名']
        },
        {
            'name': 'UI-LOGIN-0002 - 不输入密码，只输入账号登录',
            'para': ['byhy', None, '请输入密码']
        },
        {
            'name': 'UI-LOGIN-0003 - 错误的账号登录',
            'para': ['byh', '88888888', '登录失败 : 用户名或者密码错误']
        },
        {
            'name': 'UI-LOGIN-0004 - 密码少1个字符',
            'para': ['byhy', '8888888', '登录失败 : 用户名或者密码错误']
        },
        {
            'name': 'UI-LOGIN-0005 - 密码多1个字符',
            'para': ['byhy', '888888888', '登录失败 : 用户名或者密码错误']
        }
    ]

    def teststeps(self):
        # 取出参数
        username, password, expected_msg = self.para
        
        # 获取webdriver实例
        driver = GSTORE.driver
        
        STEP(1, f'测试登录场景: 用户名={username}, 密码={password}')
                
        # 输入用户名（如果提供了的话）
        if username is not None:
            username_input = driver.find_element(*登录页面.用户名输入框.locator)
            username_input.clear()
            username_input.send_keys(username)
        else:
            # 不输入用户名，保持为空
            username_input = driver.find_element(*登录页面.用户名输入框.locator)
            username_input.clear()
        
        # 输入密码（如果提供了的话）
        if password is not None:
            password_input = driver.find_element(*登录页面.密码输入框.locator)
            password_input.clear()
            password_input.send_keys(password)
        else:
            # 不输入密码，保持为空
            password_input = driver.find_element(*登录页面.密码输入框.locator)
            password_input.clear()
        
        STEP(2, '点击登录按钮')
        
        # 点击登录按钮
        login_button = driver.find_element(*登录页面.登录按钮.locator)
        login_button.click()
        
        STEP(3, f'检查是否出现预期提示: {expected_msg}')
        
        # 等待警告框出现并检查消息
        try:
            # 等待alert出现
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            actual_msg = alert.text
            
            INFO(f'实际提示信息: {actual_msg}')
            INFO(f'预期提示信息: {expected_msg}')
            
            # 验证提示信息是否与预期一致
            CHECK_POINT('提示信息检查', actual_msg == expected_msg)
            
            # 点击确定关闭alert
            alert.accept()
            
        except:
            # 如果没有弹出警告框，说明测试失败
            CHECK_POINT('确定有弹出警告框', False)



"""
## 用例 UI-LOGIN-0006

### 测试重点

正确登录    

### 测试步骤    

1. 输入正确的管理员账号 byhy
正确的密码888888888

2. 点击 登录

3. 检查左侧菜单

### 预期结果

2. 登录成功，进入管理员操作界面，界面左上角有 白月黑羽 LOGO
LOGO 元素 对应css 选择器为 `span.logo-lg`， 元素text属性值为 `白月黑羽SMS`

3. 前三项菜单名称分别为：客户，药品，订单
"""
class 登录测试_成功:
    name = 'UI-LOGIN-0006 - 登录成功'

    def teststeps(self):
        driver = GSTORE.driver
        
        STEP(1, '输入正确的管理员账号和密码')
        
        
        # 输入正确的用户名
        username_input = driver.find_element(*登录页面.用户名输入框.locator)
        username_input.clear()
        username_input.send_keys('byhy')
        
        # 输入正确的密码
        password_input = driver.find_element(*登录页面.密码输入框.locator)
        password_input.clear()
        password_input.send_keys('88888888')
        
        STEP(2, '点击登录按钮')
        
        # 点击登录按钮
        login_button = driver.find_element(*登录页面.登录按钮.locator)
        login_button.click()
        
        STEP(3, '检查登录成功的界面元素')
        
        # 等待页面跳转完成
        time.sleep(2)
        
        # 检查是否有白月黑羽LOGO
        try:
            logo_element = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, 'span.logo-lg'))
            )
            logo_text = logo_element.text
            INFO(f'LOGO文本: {logo_text}')
            
            # 验证LOGO文本是否为'白月黑羽SMS'
            CHECK_POINT('LOGO文本检查', logo_text == '白月黑羽SMS')
        except:
            CHECK_POINT('LOGO元素检查', False)
        
        STEP(4, '检查左侧菜单项')
        
        # 获取左侧菜单元素
        try:
            menu_eles = driver.find_elements(By.CSS_SELECTOR, '.sidebar-menu li span')
            menu_texts = [ele.text for ele in menu_eles]
            
            INFO(f'所有菜单项: {menu_texts}')
            
            # 检查前三项菜单名称是否为：客户，药品，订单
            expected_menus = ['客户', '药品', '订单']
            actual_menus = menu_texts[:3]
            
            CHECK_POINT('左侧菜单检查', actual_menus == expected_menus)
            
        except Exception as e:
            CHECK_POINT('左侧菜单检查', False)
    
    def teardown(self):
        # 登出
        mgr_logout()