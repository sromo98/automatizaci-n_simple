from time import sleep
from main import crear_driver

driver = crear_driver(visible=True)
try:
    for url in ("https://www.google.com", "https://hybridge.education", "https://openai.com"):
        driver.get(url)
        print(f"Página abierta: {driver.title}")
        sleep(2)
finally:
    driver.quit()
