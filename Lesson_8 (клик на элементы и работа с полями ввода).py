import time
from selenium import webdriver
#импортируем селениум
from webdriver_manager.firefox import GeckoDriverManager
#импортируем для Firefox
from selenium.webdriver.firefox.service import Service
#импортируем класс менеджер (он отвечает за установку драйвера, его открытие/закрытие)
service=Service(executable_path=GeckoDriverManager().install())
driver=webdriver.Firefox(service=service)

def Browser_open(URL):
    driver.get(URL)

driver.find_element("xpath","")


