from selenium import webdriver
from selenium.webdriver.common.by import By

# Открываем браузер
driver = webdriver.Chrome()

# Заходим на сайт РЖД
driver.get("https://www.rzd.ru")

# Берём весь текст со страницы
текст = driver.find_element(By.TAG_NAME, "body").get_attribute("textContent")

# Проверяем, есть ли нужные слова
if "Вы успешно зарегистрировались" in текст:
    if "электронной почты" in текст:
        if "сутки" in текст:
            print("Тест пройден: всё в порядке, нужно активировать профиль")
        else:
            print("Ошибка: не нашли слово 'сутки'")
    else:
        print("Ошибка: не нашли слово 'почты'")
else:
    print("Ошибка: не нашли сообщение о регистрации")

# Закрываем браузер
driver.quit()