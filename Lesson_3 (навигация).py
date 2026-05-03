import time
from selenium import webdriver
#импортируем селениум
from webdriver_manager.firefox import GeckoDriverManager
#импортируем для Firefox
from selenium.webdriver.firefox.service import Service
#импортируем класс менеджер (он отвечает за установку драйвера, его открытие/закрытие)

service=Service(executable_path=GeckoDriverManager().install())
driver=webdriver.Firefox(service=service)

driver.get('https://www.google.com/')

#driver.back() - вернуться назад
#driver.forward() - вернуться вперед
#driver.refresh() - обновить страницу
# не забываем про задержки для прогрузки
time.sleep(5)
print("I can open Firefox")
