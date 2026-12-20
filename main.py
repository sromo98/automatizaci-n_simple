import argparse
import re

from funciones_agente.obtener_clima import obtener_clima
from funciones_agente.obtener_precio_accion import obtener_precio_accion
from utils.sanitizar import sanitizar


def procesar_input(user_input):
    """Determina la intención y devuelve la función correspondiente."""
    texto = sanitizar(user_input)
    if re.search(r"\b(?:clima|temperatura)\b", texto):
        return obtener_clima
    if re.search(r"\b(?:precio|accion(?:es)?|valor)\b", texto):
        return obtener_precio_accion
    return None


def crear_driver(visible=False):
    """Inicia Chrome, con webdriver-manager o Selenium Manager."""
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.chrome.service import Service
    from webdriver_manager.chrome import ChromeDriverManager

    options = Options()
    if not visible:
        options.add_argument("--headless")
    options.add_argument("--window-size=1280,900")

    try:
        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options,
        )
    except Exception:
        # Si webdriver-manager falla, Selenium Manager intenta resolver el driver.
        driver = webdriver.Chrome(options=options)

    driver.set_page_load_timeout(30)
    return driver


def main(visible=False):
    print("Hola, soy tu asistente virtual. ¿En qué puedo ayudarte hoy?")
    print("Consulta el clima o una acción. Escribe 'salir' para terminar.")
    driver = None

    try:
        while True:
            user_input = sanitizar(input("---> ").strip())

            if not user_input:
                continue
            if user_input in ("salir", "exit", "quit", "adios"):
                break

            funcion_agente = procesar_input(user_input)
            if funcion_agente is None:
                print(">>> No entendí tu solicitud. Prueba preguntando por clima o acciones.")
                continue

            # El navegador solo se necesita para la habilidad de clima.
            if funcion_agente is obtener_clima and driver is None:
                try:
                    driver = crear_driver(visible)
                except Exception as error:
                    print(f">>> No se pudo iniciar Chrome: {error}")
                    print(">>> Comprueba que Google Chrome esté instalado.")
                    continue

            try:
                respuesta = funcion_agente(driver, user_input)
                print(f">>> {respuesta}")
            except Exception as error:
                print(f">>> Ocurrió un error: {error}")

    except (KeyboardInterrupt, EOFError):
        pass
    finally:
        if driver is not None:
            driver.quit()
        print("\n>>> ¡Hasta luego!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Chatbot de clima y acciones")
    parser.add_argument("--visible", action="store_true", help="Muestra Chrome")
    args = parser.parse_args()
    main(args.visible)
