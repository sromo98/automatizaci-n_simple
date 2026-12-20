from urllib.parse import urlencode

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from main import crear_driver

empresa = "Microsoft"
driver = crear_driver()
try:
    driver.get("https://www.google.com/search?" + urlencode({
        "q": f"precio acción {empresa}", "hl": "es"
    }))
    # Este selector es el del ejercicio: puede cambiar con el tiempo.
    precio = WebDriverWait(driver, 12).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "span[jsname='vWLAgc']"))
    ).text
    print(f"{empresa}: {precio} (texto mostrado por Google)")
except TimeoutException:
    print("Google no mostró el selector del ejercicio. La interfaz puede haber cambiado.")
finally:
    driver.quit()
