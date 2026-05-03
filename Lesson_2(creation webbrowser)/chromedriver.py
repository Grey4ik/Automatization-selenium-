from selenium import webdriver
#импортируем селениум
from webdriver_manager.chrome import ChromeDriverManager
#импортируем для Chrome
from selenium.webdriver.chrome.service import Service
#импортируем класс менеджер (он отвечает за установку драйвера, его открытие/закрытие)

service=Service(executable_path=ChromeDriverManager().install())
driver=webdriver.Chrome(service=service)

print("I can open Chrome")