# Chatbot de clima y acciones

Proyecto educativo en Python. El chatbot interpreta preguntas mediante palabras clave, consulta el clima con Selenium y recupera la última cotización disponible con yfinance.

## 1. Requisitos

- Python 3 (compruébalo con `python --version` o `py --version`).
- Visual Studio Code, Git y Google Chrome.
- Conexión a internet para las consultas y la descarga del controlador.
- Tu repositorio de GitHub de la actividad.

## 2. Clonar y abrir el repositorio

En GitHub, abre el repositorio de la tarea, selecciona Code y copia su URL HTTPS. En PowerShell, escribe:

```powershell
git clone "PEGA_AQUI_LA_URL_DE_TU_REPOSITORIO"
cd "NOMBRE_DE_TU_REPOSITORIO"
code .
```

Sustituye los ejemplos con la URL y el nombre reales. Si ya clonaste el repositorio, no vuelvas a clonarlo: ábrelo directamente en Visual Studio Code.

Desde VS Code, abre Terminal > New Terminal. Confirma que estás en la carpeta raíz.

## 3. Preparar la estructura

Extrae el ZIP en una carpeta temporal. Copia **el contenido** de la carpeta Chatbot_Python a la raíz del repositorio que clonaste. No elimines la carpeta oculta .git ni sobrescribas archivos del profesor sin compararlos primero. Si el repositorio ya incluye requirements.txt, agrega solo las dependencias que falten.

La estructura final debe verse así:

```text
funciones_agente/
  __init__.py
  obtener_clima.py
  obtener_precio_accion.py
utils/
  __init__.py
  sanitizar.py
main.py
agente_selenium.py
requirements.txt
test_chatbot.py
prueba_selenium.py
prueba_selenium2.py
prueba_selenium3.py
.gitignore
README.md
```

Los archivos __init__.py identifican paquetes de Python. La carpeta utils contiene utilidades reutilizables; funciones_agente contiene las habilidades. No necesitas agregar código adicional a __init__.py.

## 4. Crear y activar el entorno virtual (Windows)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Si Windows no reconoce python, prueba `py -m venv .venv`. Si PowerShell bloquea Activate.ps1, puedes ejecutar los comandos sin activación explícita, usando el Python del entorno:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

En macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

En VS Code: Ctrl+Shift+P (Cmd+Shift+P en Mac), Python: Select Interpreter y elige el intérprete de .venv.

## 5. Comprender y probar la clasificación del texto

El archivo utils/sanitizar.py usa unicodedata para convertir el texto en minúsculas y remover marcas diacríticas. Por ejemplo: «ACCIÓN» se convierte en «accion».

El archivo main.py contiene procesar_input. Esta función reconoce palabras como clima y temperatura, o precio, accion y valor. Devuelve la función correspondiente, no la ejecuta todavía. Si no identifica una intención, devuelve None.

Ejecuta estas pruebas rápidas antes de probar internet:

```powershell
python -m unittest -v
```

Las pruebas incluyen entradas con tildes, extracción de ciudades y empresas, clasificación, ticker y cotización simulada. En la revisión local pasaron las nueve pruebas; no dependen de una conexión real.

## 6. Practicar Selenium

Ejecuta los tres scripts en orden, desde la terminal:

```powershell
python prueba_selenium.py
python prueba_selenium2.py
python prueba_selenium3.py
```

- prueba_selenium.py: abre Chrome visiblemente y navega entre Google, Hybridge y OpenAI. Después cierra el navegador.
- prueba_selenium2.py: obtiene un encabezado h2 (o h1 si no aparece el h2) de OpenAI en modo silencioso. El texto real puede cambiar respecto al ejemplo del curso.
- prueba_selenium3.py: busca el precio de Microsoft en Google, usando el selector del ejercicio. Si Google muestra una verificación o cambia el HTML, devuelve un mensaje de error. El precio final del chatbot se obtiene mediante yfinance.

Estos programas comparten crear_driver() de main.py. El modo headless ejecuta Chrome sin mostrar una ventana; webdriver-manager intenta instalar el controlador adecuado, y Selenium Manager actúa como alternativa.

## 7. Consultar el clima

Abre funciones_agente/obtener_clima.py. Esta habilidad:

1. Extrae la ciudad de la frase.
2. Construye una URL de Google con la búsqueda de temperatura en grados Celsius.
3. Usa driver.get para navegar.
4. Espera a que aparezca el elemento de temperatura mediante WebDriverWait.
5. Lee el texto, la ubicación y las condiciones cuando están disponibles.

Los identificadores de Google (wob_tm, wob_loc, wob_dc) no son una API oficial y pueden cambiar. Si el script falla, abre Chrome en modo visible:

```powershell
python main.py --visible
```

Haz la búsqueda de clima. Si Google muestra su tarjeta meteorológica, usa F12 o clic derecho > Inspeccionar para verificar los atributos presentes. Si identificas selectores diferentes, cambia los localizadores en obtener_clima.py. Si aparece una verificación o bloqueo, no intentes evadirlo; vuelve a realizar la prueba manualmente o informa al instructor.

## 8. Consultar acciones

Abre funciones_agente/obtener_precio_accion.py. Esta habilidad convierte nombres comunes a tickers, por ejemplo Microsoft → MSFT, Tesla → TSLA y Apple → AAPL.

Para nombres que no estén en el diccionario, intenta buscarlos con yfinance. Si aparecen varias acciones compatibles, solicita un ticker específico para no elegir una equivocada.

Después consulta yf.Ticker(ticker).fast_info para recuperar el último precio y la divisa. Si esa consulta no funciona, utiliza el último cierre disponible del historial, indicando su fecha. Los precios pueden tener retraso o corresponder a la última sesión, y las consultas pueden fallar por restricciones del servicio. No se inventan valores ni divisas.

La función acepta driver para conservar una interfaz uniforme, pero esta habilidad no necesita Selenium.

## 9. Probar el chatbot completo

```powershell
python main.py
```

También se admite:

```powershell
python agente_selenium.py
```

Introduce una consulta a la vez:

```text
clima en Guadalajara
temperatura en Nueva York
¿Cuál es el precio de la acción de Microsoft?
precio acción Tesla
accion apple
hola
salir
```

Comprueba que se devuelve el clima, la cotización con ticker y divisa, una respuesta de ayuda ante una consulta desconocida y un mensaje de despedida. Los precios y temperaturas de tu ejecución deben proceder de las fuentes reales, no de valores fijos en el código.

## 10. Subir los cambios a GitHub

No necesitas abrir un repositorio nuevo si ya tienes el de la tarea.

```powershell
git status
git add main.py agente_selenium.py requirements.txt test_chatbot.py utils funciones_agente prueba_selenium.py prueba_selenium2.py prueba_selenium3.py .gitignore
git status
git commit -m "Implementa chatbot de clima y acciones"
git push
```

Agrega README.md al commit solo si quieres entregar esta guía y el repositorio no requiere conservar el README original. Si Git solicita upstream, ejecuta git branch --show-current para conocer la rama y usa git push -u origin NOMBRE_DE_LA_RAMA. No subas .venv ni credenciales.

En GitHub, refresca el repositorio para confirmar que aparecen los cambios.

## 11. Grabar la demostración y entregar

En Windows: abre Xbox Game Bar con Win+G (si está disponible), o usa la grabadora de pantalla que prefieras. No muestres credenciales.

1. Muestra el proyecto y el entorno virtual.
2. Ejecuta python main.py.
3. Realiza una consulta de clima y al menos una de acciones.
4. Escribe hola para mostrar el manejo de una intención desconocida.
5. Escribe salir para cerrar correctamente.
6. Detén y revisa la grabación.
7. Sube los cambios a GitHub y el video a la plataforma de la actividad.

## Soluciones rápidas

- ModuleNotFoundError: selecciona el Python de .venv y ejecuta python -m pip install -r requirements.txt.
- No se reconoce code: abre la carpeta desde Archivo > Abrir carpeta en VS Code.
- ChromeDriver: asegúrate de que Chrome esté instalado y actualizado; revisa la conexión.
- No se obtiene un precio: intenta con MSFT, AAPL, TSLA u otro ticker exacto; Yahoo Finance puede limitar consultas.
- No aparece el clima: revisa la búsqueda en modo visible; los selectores dependen del HTML de Google.
- El script se queda esperando: escribe salir para terminar, o Ctrl+C.

## Referencias útiles

- Selenium: https://www.selenium.dev/documentation/webdriver/waits/
- yfinance: https://ranaroussi.github.io/yfinance/
- yfinance Search: https://ranaroussi.github.io/yfinance/reference/api/yfinance.Search.html

## Alcance y decisiones de implementación

El proyecto mantiene la estructura y habilidades solicitadas. Se agregó un modo visible para diagnosticar problemas, una búsqueda de tickers desconocidos y la apertura de Chrome únicamente cuando se solicita el clima, de modo que el precio de acciones puede consultarse sin el navegador.

Se validó la sintaxis de los archivos y se ejecutaron nueve pruebas unitarias sin internet. Las pruebas reales contra Google y Yahoo Finance no se ejecutaron en el entorno de preparación, por lo que debes verificarlas en tu computadora. Las preguntas del curso que aparecen solo como enlaces internos no están disponibles en las instrucciones copiadas.
