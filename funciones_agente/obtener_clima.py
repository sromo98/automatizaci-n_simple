import re
from urllib.parse import urlencode

from utils.sanitizar import sanitizar
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


def extraer_ciudad(consulta):
    texto = sanitizar(consulta).strip()

    coincidencia = re.search(
        r"\b(?:clima|temperatura)\b(.*)", texto
    )

    if not coincidencia:
        return ""

    ciudad = coincidencia.group(1).strip()

    ciudad = re.sub(
        r"^(?:(?:actual|en|de)\b\s*)+", "", ciudad
    )

    return ciudad.strip(" ¿?¡!.,;:")


def obtener_clima(driver, consulta):
    ciudad = extraer_ciudad(consulta)

    if not ciudad:
        return "Escribe una ciudad, por ejemplo: clima en Guadalajara."

    if driver is None:
        return "No se pudo iniciar Chrome."

    url = "https://www.google.com/search?" + urlencode({
        "q": f"clima actual en {ciudad} grados Celsius",
        "hl": "es"
    })

    try:
        driver.get(url)

        temperatura = WebDriverWait(driver, 25).until(
            lambda d: d.find_element(
                By.ID, "wob_tm"
            ).get_attribute("textContent").strip()
        )

        def texto_opcional(id_elemento):
            elementos = driver.find_elements(
                By.ID, id_elemento
            )

            if elementos:
                return elementos[0].text.strip()

            return ""

        lugar = texto_opcional("wob_loc") or ciudad
        condicion = texto_opcional("wob_dc")

        if temperatura == "--":
            return "Temperatura no disponible."

        respuesta = f"Clima en {lugar}: {temperatura} °C"

        if condicion:
            respuesta += f" | {condicion}"

        return respuesta + " (fuente: Google)."

    except (TimeoutException, WebDriverException):
        return f"No pude obtener el clima de {ciudad}."

        def texto_opcional(id_elemento):
            elementos = driver.find_elements(By.ID, id_elemento)
            return elementos[0].text.strip() if elementos else ""

        if not temperatura or temperatura == "--":
            return "Google no mostró una temperatura válida."

        lugar = texto_opcional("wob_loc") or f"consulta: {ciudad}"
        condicion = texto_opcional("wob_dc")
        respuesta = f"Clima en {lugar}: {temperatura} °C"
        if condicion:
            respuesta += f" | {condicion}"
        return respuesta + " (fuente: Google)."

    except (TimeoutException, WebDriverException):
        return (
            f"No pude obtener el clima de {ciudad}. "
            "Google pudo cambiar su interfaz o pedir una verificación. "
            "Prueba otra ciudad o ejecuta python main.py --visible para revisar."
        )
