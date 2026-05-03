import time
from selenium import webdriver
#импортируем селениум
from webdriver_manager.firefox import GeckoDriverManager
#импортируем для Firefox
from selenium.webdriver.firefox.service import Service
#импортируем класс менеджер (он отвечает за установку драйвера, его открытие/закрытие)

service=Service(executable_path=GeckoDriverManager().install())
driver=webdriver.Firefox(service=service)

driver.get('https://www.strangerthingstv.ru/?hl=ru_RU')
html_page=driver.page_source#переменная с исходным кодом страницы
print(html_page)
"""

url=driver.current_url
title=driver.title
#url=driver.current_url (current_url- помогает узнать url страницы)
print('URL страницы ' +url)
print('Текущий заголовок ' +title)


"""
time.sleep(5)
driver.close()
print("I can open Firefox")

#assert url=='https://www.strangerthingstv.ru/?hl=ru_RU', "Ошибка в URL" #условие для данных библиотек после assert идет условие, а после запятойчто нужно делать если неправильно условие
#assert title=="Очень странные дела смотреть онлайн бесплатно","Данный заголовок не совпадает с нужным!"