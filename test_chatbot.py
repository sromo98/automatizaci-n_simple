import sys
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from main import procesar_input
from funciones_agente.obtener_clima import extraer_ciudad, obtener_clima
from funciones_agente.obtener_precio_accion import (
    extraer_empresa, obtener_precio_accion, resolver_ticker,
)
from utils.sanitizar import sanitizar


class TestChatbot(unittest.TestCase):
    def test_sanitizar(self):
        self.assertEqual(sanitizar("Oaxaca de Juárez"), "oaxaca de juarez")
        self.assertEqual(sanitizar("PRECIO DE LA ACCIÓN"), "precio de la accion")
        self.assertEqual(sanitizar("NIÑO, Pingüino"), "nino, pinguino")

    def test_intencion_clima(self):
        self.assertIs(procesar_input("CLIMA en Oaxaca"), obtener_clima)
        self.assertIs(procesar_input("Temperatura en Nueva York"), obtener_clima)

    def test_intencion_accion(self):
        self.assertIs(procesar_input("¿Cuál es el precio de la acción de Microsoft?"), obtener_precio_accion)
        self.assertIs(procesar_input("ACCIÓN Apple"), obtener_precio_accion)

    def test_intencion_desconocida(self):
        self.assertIsNone(procesar_input("Hola"))
        self.assertIsNone(procesar_input("interaccion"))

    def test_extraer_ciudad(self):
        self.assertEqual(extraer_ciudad("clima en Oaxaca de Juárez"), "oaxaca de juarez")
        self.assertEqual(extraer_ciudad("temperatura actual en Nueva York?"), "nueva york")
        self.assertEqual(extraer_ciudad("clima"), "")

    def test_extraer_empresa(self):
        self.assertEqual(extraer_empresa("¿Cuál es el precio de la acción de Microsoft?"), "microsoft")
        self.assertEqual(extraer_empresa("Acción Apple"), "apple")
        self.assertEqual(extraer_empresa("precio de AMXL.MX"), "amxl.mx")
        self.assertEqual(extraer_empresa("precio"), "")

    def test_ticker_conocido(self):
        self.assertEqual(resolver_ticker("microsoft", None), ("MSFT", ""))
        self.assertEqual(resolver_ticker("tsla", None), ("TSLA", ""))

    def test_busqueda_ticker(self):
        yf_falso = SimpleNamespace(Search=lambda *args, **kwargs: SimpleNamespace(
            quotes=[{"quoteType": "EQUITY", "symbol": "AMXL.MX"}]
        ))
        self.assertEqual(resolver_ticker("amxl.mx", yf_falso), ("AMXL.MX", ""))

    def test_cotizacion_simulada(self):
        yf_falso = SimpleNamespace(Ticker=lambda ticker: SimpleNamespace(
            fast_info={"last_price": 125.25, "currency": "USD"}
        ))
        with patch.dict(sys.modules, {"yfinance": yf_falso}):
            respuesta = obtener_precio_accion(None, "precio Microsoft")
        self.assertIn("MSFT", respuesta)
        self.assertIn("125.25 USD", respuesta)
        self.assertIn("puede tener retraso", respuesta)


if __name__ == "__main__":
    unittest.main()
