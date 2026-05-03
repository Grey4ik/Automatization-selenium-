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

def Browser_close():
    driver.close()

def Browser_info():
    url = driver.current_url
    title = driver.title
    print('URL страницы ' + url)
    print('Заголовок страницы ' + title)

def pause(n):
    time.sleep(n)



#driver.find_element() - ищет элемент

Browser_open("https://moskva.mts.ru/personal")
Browser_info()
pause(10)
Browser_close()

#driver.back() - вернуться назад
#driver.forward() - вернуться вперед
#driver.refresh() - обновить страницу
# не забываем про задержки для прогрузки
time.sleep(5)
print("I can open Firefox")
