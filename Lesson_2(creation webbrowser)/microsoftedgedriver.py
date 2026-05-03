from selenium import webdriver

#импортируем селениум
from webdriver_manager.microsoft import EdgeChromiumDriverManager
#импортируем для Edge
from selenium.webdriver.edge.service import Service
#импортируем класс менеджер (он отвечает за установку драйвера, его открытие/закрытие)

service=EdgeChromiumDriverManager(executable_path=EdgeChromiumDriverManager().install())
driver=webdriver.Edge(service=service)

print("I can open Microsoft")
