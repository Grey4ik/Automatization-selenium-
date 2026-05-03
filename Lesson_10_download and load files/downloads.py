import time
from selenium import webdriver
#импортируем селениум
from webdriver_manager.firefox import GeckoDriverManager
#импортируем для Firefox
from selenium.webdriver.firefox.service import Service
#импортируем класс менеджер (он отвечает за установку драйвера, его открытие/закрытие)
service=Service(executable_path=GeckoDriverManager().install())
options=webdriver.FirefoxOptions()
options.page_load_strategy="normal"#или "eager"(прогружает только саму страницу- ее структуру но не картинки и доп мешуру)

def Settings(headless=False,private=False,ignore_certificate_errors=False,size_screen=False):
    if headless==True:
        options.add_argument("--headless")  # безголовый режим - когда программа запускается и при этом она не требует ресурсов для ото,hf;tybz
    if private==True: #или incognito для Chrome
        options.add_argument("--private")  # режим инкогнито(для Firefox --private, а для Chrome --incognito)
    if ignore_certificate_errors==True: #или incognito для Chrome
        options.add_argument("--ignore-certificate-errors")  #опция для сайтов, у которых закончился сертификат
    if size_screen==True:
        options.add_argument("--windows-size=600,600")#для открытия окна определенного размера
    if size_screen==True:
        options.add_argument("--disable-cache") #отключение кеширования
#НАСТРОЙКА ЗДЕСЬ!  НАСТРОЙКА ЗДЕСЬ!  НАСТРОЙКА ЗДЕСЬ!  НАСТРОЙКА ЗДЕСЬ!  НАСТРОЙКА ЗДЕСЬ!  НАСТРОЙКА ЗДЕСЬ!  НАСТРОЙКА ЗДЕСЬ!  НАСТРОЙКА ЗДЕСЬ!
Settings(False,False,False,False)
#НАСТРОЙКА ЗДЕСЬ!  НАСТРОЙКА ЗДЕСЬ!  НАСТРОЙКА ЗДЕСЬ!  НАСТРОЙКА ЗДЕСЬ!  НАСТРОЙКА ЗДЕСЬ!  НАСТРОЙКА ЗДЕСЬ!  НАСТРОЙКА ЗДЕСЬ!  НАСТРОЙКА ЗДЕСЬ!

driver=webdriver.Firefox(service=service,options=options)

def size_screen(number1,number2):
    driver.set_window_size(number1,number2)#размер окна браузера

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

def authorization(login,password):
    login_field = driver.find_element("xpath", "//input[@name='email']")
    login_field.click()
    login_field.send_keys(login)

    password_field = driver.find_element("xpath", "//input[@name='password']")
    password_field.click()
    password_field.send_keys(password)
    driver.find_element("id", "xdgetr9350_3_1").click()



Browser_open("https://edu.astrolognegrey.site/cms/system/login?required=true")

authorization("opti38@mail.ru","04012006Danya")





pause(2)
Browser_info()
pause(600)
Browser_close()

print("I can open Firefox")
