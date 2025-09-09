from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://www.rzd.ru")

    # Ищем элемент, который содержит нужный текст
    element = driver.find_element(By.XPATH, "//*[contains(text(), 'Вы успешно зарегистрировались')]")

    # Получаем весь текст этого элемента и его детей
    full_text = element.get_attribute("textContent").strip()

    if "Вы успешно зарегистрировались" in full_text:
        print("Тест пройден: сообщение об успешной регистрации найдено")
    else:
        print("Ошибка: не найдено сообщение об успешной регистрации")

except Exception as e:
    print("Произошла ошибка:", str(e))

finally:
    driver.quit()