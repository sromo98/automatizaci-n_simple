from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from main import crear_driver

driver = crear_driver(visible=True)

try:
    driver.get("https://openai.com")

    encabezados = WebDriverWait(driver, 20).until(
        lambda d: [
            elemento.text.strip()
            for elemento in d.find_elements(
                By.CSS_SELECTOR, "h1, h2"
            )
            if elemento.is_displayed()
            and elemento.text.strip()
        ]
    )

    print("Encabezado encontrado:", encabezados[0])

except TimeoutException:
    print("No se encontró un encabezado visible.")
    print("Título de la página:", driver.title)
    print("URL:", driver.current_url)

finally:
    driver.quit()
