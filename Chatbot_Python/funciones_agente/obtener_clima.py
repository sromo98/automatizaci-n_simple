import re
from urllib.parse import urlencode

from utils.sanitizar import sanitizar


def extraer_ciudad(consulta):
    """Extrae la ciudad de expresiones como 'clima en Oaxaca de Juárez'."""
    texto = sanitizar(consulta).strip()
    coincidencia = re.search(r"\b(?:clima|temperatura)\b(.*)", texto)
    if not coincidencia:
        return ""
    ciudad = coincidencia.group(1).strip()
    ciudad = re.sub(r"^(?:(?:actual|en|de)\b\s*)+", "", ciudad)
    ciudad = re.sub(r"\s+por favor$", "", ciudad)
    return ciudad.strip(" ¿?¡!.,;:")


def obtener_clima(driver, consulta):
    """Busca el clima en Google y extrae los datos mediante Selenium."""
    from selenium.common.exceptions import TimeoutException, WebDriverException
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    ciudad = extraer_ciudad(consulta)
    if not ciudad:
        return "Escribe una ciudad, por ejemplo: clima en Guadalajara."

    if driver is None:
        return "No se pudo iniciar Chrome para consultar el clima."

    url = "https://www.google.com/search?" + urlencode({
        "q": f"clima actual en {ciudad} grados Celsius", "hl": "es"
    })

    try:
        driver.get(url)
        temperatura = WebDriverWait(driver, 12).until(
            EC.visibility_of_element_located((By.ID, "wob_tm"))
        ).text.strip()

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
