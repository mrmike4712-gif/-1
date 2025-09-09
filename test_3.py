from selenium import webdriver

driver = webdriver.Chrome()

try:
    # Открываем сайт
    driver.get("https://www.rzd.ru")

    # Получаем текущий URL
    current_url = driver.current_url

    # Проверяем, что URL содержит "rzd.ru"
    if "rzd.ru" in current_url:
        print("Тест пройден: Открыт правильный сайт — rzd.ru")
    else:
        print("Тест не пройден: URL не содержит rzd.ru")

except Exception as e:
    print("Ошибка:", str(e))

finally:
    driver.quit()