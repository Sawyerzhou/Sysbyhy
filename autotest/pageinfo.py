from selenium.webdriver.common.by import By

urlprefix = 'http://127.0.0.1'

class 登录页面:
    url = '/mgr/sign.html'
    downloaded_html = 'ai/webpages/sign.html'
    class 用户名输入框:
        locator = By.ID, 'username'
    class 密码输入框:
        locator = By.ID, 'password'
    class 登录按钮:
        locator = By.CSS_SELECTOR, 'button.btn-primary'


class 主页:
    url = '/mgr'
    downloaded_html = 'ai/webpages/main.html'

    class 导航栏:
        locator = By.CLASS_NAME, 'main-header'
        class 用户信息:
            locator = By.CLASS_NAME, 'user-menu'
            class 退出登录按钮:
                可见依赖 = "先点击上层用户信息"
                locator = By.CSS_SELECTOR, 'div.pull-right a.btn-default'

    class 左边菜单:
        locator = By.CSS_SELECTOR, 'aside.main-sidebar'
        class 客户:
            locator = By.CSS_SELECTOR, 'a[href="#/customers"]'
        class 药品:
            locator = By.CSS_SELECTOR, 'a[href="#/medicines"]'
        class 订单:
            locator = By.CSS_SELECTOR, 'a[href="#/orders"]'


# 点击 添加数据按钮 后，才能显示添加数据界面
class 添加数据按钮:
    locator = By.CSS_SELECTOR, 'button.btn-green.btn-outlined.btn-md'

# 点击 确定提交 按钮 后，才能提交数据
class 确定提交按钮: 
    locator = By.XPATH, "//button[contains(text(), '创建')]"    



class 客户管理:
    url = '/mgr/#/customers'
    downloaded_html = 'ai/webpages/customers.html'

    class 添加数据元素列表:
        可见依赖 = "先点击 添加数据按钮"
        locator = By.CSS_SELECTOR, '.add-one-area .form-control'
                
        客户名输入框    = "列表元素[0]"
        联系电话输入框  = "列表元素[1]"
        地址输入框     = "列表列表[2]"

    class 客户列表项:
        locator = By.CSS_SELECTOR, '.search-result-item'

        class 名称:
            locator = By.CSS_SELECTOR, '.search-result-item-field:nth-child(1) span:nth-child(2)'

        class 联系电话:
            locator = By.CSS_SELECTOR, '.search-result-item-field:nth-child(2) span:nth-child(2)'

        class 地址:
            locator = By.CSS_SELECTOR, '.search-result-item-field:nth-child(3) span:nth-child(2)' 

        class 删除按钮:
            locator = By.XPATH, ".//label[contains(text(), '删除')]"

        class 编辑按钮:
            locator = By.XPATH, ".//label[contains(text(), '编辑')]"

        class 编辑数据元素列表:
            可见依赖 = "先点击 编辑按钮"
            locator = By.CSS_SELECTOR, '.form-control'  # 通过列表项 元素调用 find_elements 获取
                    
            客户名输入框    = "列表元素[0]"
            联系电话输入框  = "列表元素[1]"
            地址输入框     = "列表列表[2]"

        class 编辑后确定按钮:
            locator = By.XPATH, ".//label[contains(text(), '确定')]"


class 药品管理:
    url = '/mgr/#/medicines'
    downloaded_html = 'ai/webpages/medicines.html'

    class 添加数据元素列表:
        可见依赖 = "先点击 添加数据按钮"
        locator = By.CSS_SELECTOR, '.add-one-area .form-control'
        
        名称输入框  = "列表元素[0]"
        编号输入框  = "列表元素[1]"
        描述输入框  = "列表列表[2]"


    class 药品列表项:
        locator = By.CSS_SELECTOR, '.search-result-item'

        class 名称:
            locator = By.CSS_SELECTOR, '.search-result-item-field:nth-child(1) span:nth-child(2)'

        class 编号:
            locator = By.CSS_SELECTOR, '.search-result-item-field:nth-child(2) span:nth-child(2)'

        class 描述:
            locator = By.CSS_SELECTOR, '.search-result-item-field:nth-child(3) span:nth-child(2)' 

        class 删除按钮:
            locator = By.XPATH, ".//label[contains(text(), '删除')]"



class 订单管理:
    url = '/mgr/#/orders'
    downloaded_html = 'ai/webpages/orders.html'

    class 添加数据元素列表:
        可见依赖 = "先点击 添加数据按钮"
        locator = By.CSS_SELECTOR, '.add-one-area .form-control'
        
        订单名称输入框  = "列表元素[0]"
        客户查找输入框  = "列表元素[1]"
        药品查找输入框  = "列表列表[2]"

        class 客户选择框:
            locator = By.CSS_SELECTOR, '.add-one-area .col-lg-8 > div:nth-child(2) select'
            class 选项1: # 必须点击，才能选中
                locator = By.CSS_SELECTOR, '.add-one-area .col-lg-8 > div:nth-child(2) select option'

        class 药品选择框:
            locator = By.CSS_SELECTOR, '.add-one-area .col-lg-8 > div:nth-child(3) select'
            class 选项1: # 必须点击，才能选中
                locator = By.CSS_SELECTOR, '.add-one-area .col-lg-8 > div:nth-child(3) select option'

        class 药品数量输入框1:
            locator = By.XPATH, "//div[contains(text(), '药品（数量）：')]/div/input"  

    class 订单列表项:
        locator = By.CSS_SELECTOR, '.search-result-item'

        class 名称:
            locator = By.CSS_SELECTOR, '.search-result-item-field:nth-child(1) span:nth-child(2)'

        class 日期:
            locator = By.CSS_SELECTOR, '.search-result-item-field:nth-child(2) span:nth-child(2)'

        class 客户:
            locator = By.CSS_SELECTOR, '.search-result-item-field:nth-child(3) span:nth-child(2)'

        class 药品:
            locator = By.CSS_SELECTOR, '.search-result-item-field:nth-child(4) p'

        class 删除按钮:
            locator = By.XPATH, ".//label[contains(text(), '删除')]"