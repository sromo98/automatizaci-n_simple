from urllib.parse import urlencode
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from main import crear_driver

empresa = "Microsoft"
driver = crear_driver(visible=True)

try:
    driver.get(
        "https://www.google.com/search?" +
        urlencode({"q": f"precio acción {empresa}", "hl": "es"})
    )

    precio = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "span[jsname='vWLAgc']")
        )
    ).text

    print(f"{empresa}: {precio}")

except TimeoutException:
    print("No se encontró el precio.")
    print("Título:", driver.title)

finally:
    input("Presiona Enter para cerrar Chrome...")
    driver.quit()