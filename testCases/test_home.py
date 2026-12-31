from pages.homepage import Home
from selenium.webdriver.support.wait import WebDriverWait
from pages import loginpage
from selenium.webdriver.support import expected_conditions as EC

class Test_home:

    baseURL = "https://www.staging.aldoshoes.in/"
    username = "sourav@theretailinsights.com"
    password = "Abcd@0134"

    def test_Homepage_Title(self, driver):
        driver.get(self.baseURL)
        wait = WebDriverWait(driver, 20)

        wait.until(EC.title_is("Shop for stylish shoes and accessories for men and women | Aldo Shoes"))

        actual_title = driver.title

        if actual_title =="Shop for stylish shoes and accessories for men and women | Aldo Shoe":
            assert True
        else:
            assert False


    def test_Login_Navigation(self, driver):
        driver.get(self.baseURL)
        hp = Home(driver)
        hp.clickLogin()



