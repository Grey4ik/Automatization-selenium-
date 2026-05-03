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



#ID = "id"
#XPATH = "xpath"-ищи в инете
#NAME = "name"
#CLASS_NAME = "class name"
#CSS_SELECTOR = "css selector"-ищи в инете
#LINK_TEXT= "link text"-ищи в инете
#PARTIAL_LINK_TEXT="partial link text"-ищи в инете
#TAG_NAME="tag name"-ищи в инете

"""

#assert url=='https://www.strangerthingstv.ru/?hl=ru_RU', "Ошибка в URL" #условие для данных библиотек после assert идет условие, а после запятойчто нужно делать если неправильно условие
#assert title=="Очень странные дела смотреть онлайн бесплатно","Данный заголовок не совпадает с нужным!"
"""