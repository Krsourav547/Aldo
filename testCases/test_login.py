"""Sites-aldo-shoes-Site"""

"""
  textbox_email_id="login-form-email"
  textbox_password_id="login-form-password"
  button_login_xpath="//button[contains(text(),'LOGIN')]"
  link_logout_xpath="//*[contains(text(),'LOGOUT')]"
  """

"""
    def setUserName(self,username):
        self.driver.find_element(By.ID,self.textbox_email_id).clear()
        self.driver.find_element(By.ID,self.textbox_email_id).send_keys(username)

    def setPassword(self,password):
        self.driver.find_element(By.ID, self.textbox_password_id).clear()
        self.driver.find_element(By.ID,self.textbox_password_id).senk_keys(password)

    def clickLogin(self):
        self.driver.find_element(By.XPATH,self.button_ligin_xpath).click()

    def clickLogout(self):
        self.driver.find_element(By.XPATH,self.link_logout_xpath).click()
"""