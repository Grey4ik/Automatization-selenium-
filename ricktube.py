import time
from selenium import webdriver#импортируем селениум
from webdriver_manager.firefox import GeckoDriverManager#импортируем для Firefox
from selenium.webdriver.firefox.service import Service#импортируем класс менеджер (он отвечает за установку драйвера, его открытие/закрытие)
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

def Browser_parsing(text):
    pause(3)
    button_primary=driver.find_element("xpath","//button[text()='Понятно']")
    button_primary.click()
    pause(8)

    authorization_button=driver.find_element("link text","Войти")
    authorization_button.click()
    pause(5)
    login=driver.find_element("id","loginName")
    login.clear()
    login.send_keys("opti38@mail.ru")
    pause(5)
    submit_button = driver.find_element("id", "submit-button")
    submit_button.click()
    pause(5)
    password = driver.find_element("id", "password")
    password.send_keys("04012006School")
    submit_button = driver.find_element("id", "submit-button")
    submit_button.click()
    pause(3)

    input_field=driver.find_element("xpath", "//input[@class='form-control me-2']")
    input_field.send_keys(text)
    pause(3)
    find_button=driver.find_element("xpath","//button[@type='submit']")
    find_button.click()




Browser_open("https://ricktube.ru/")
Browser_info()
Browser_parsing("https://www.youtube.com/watch?v=AgRmJ6cFS0w")
pause(3600)
Browser_close()



