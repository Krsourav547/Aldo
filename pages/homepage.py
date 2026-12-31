from selenium.webdriver.common.by import By

class Home:
    link_login_xpath= "//div[@class='justify-content-center align-items-center login-header-aldo']//span[@class='user-message my_ac'][normalize-space()='Login']"


    def __init__(self,driver):
       self.driver = driver

    def clickLogin(self):
        self.driver.find_element(By.XPATH,self.link_login_xpath).click()

