import math
import re

from utils.sanitizar import sanitizar


COMPANY_TICKERS = {
    "microsoft": "MSFT",
    "apple": "AAPL",
    "google": "GOOGL",
    "alphabet": "GOOGL",
    "amazon": "AMZN",
    "tesla": "TSLA",
    "meta": "META",
    "facebook": "META",
    "netflix": "NFLX",
    "nvidia": "NVDA",
    "apple inc": "AAPL",
    "microsoft corp": "MSFT",
    "tesla motors": "TSLA",
}


def extraer_empresa(consulta):
    """Separa el nombre de la empresa del texto de la solicitud."""
    texto = sanitizar(consulta).strip()
    coincidencia = re.search(r"\b(?:precio|valor|accion(?:es)?)\b(.*)", texto)
    if not coincidencia:
        return ""
    empresa = coincidencia.group(1).strip()
    empresa = re.sub(
        r"^(?:(?:actual|de|del|la|las|el|los|accion(?:es)?|en|bolsa)\b\s*)+",
        "", empresa,
    )
    empresa = re.sub(r"\s+por favor$", "", empresa)
    return empresa.strip(" ¿?¡!.,;:")


def resolver_ticker(empresa, yf):
    """Devuelve (ticker, mensaje de ayuda), sin adivinar si hay ambigüedad."""
    if empresa in COMPANY_TICKERS:
        return COMPANY_TICKERS[empresa], ""

    if empresa.upper() in COMPANY_TICKERS.values():
        return empresa.upper(), ""

    resultados = yf.Search(
        empresa, max_results=5, news_count=0
    ).quotes
    acciones = [
        item for item in resultados
        if item.get("quoteType") == "EQUITY" and item.get("symbol")
    ]

    for accion in acciones:
        if accion["symbol"].upper() == empresa.upper():
            return accion["symbol"], ""

    exactas = [
        accion for accion in acciones
        if empresa in (
            sanitizar(accion.get("shortname") or ""),
            sanitizar(accion.get("longname") or ""),
        )
    ]
    simbolos_exactos = list(dict.fromkeys(a["symbol"] for a in exactas))
    if len(simbolos_exactos) == 1:
        return simbolos_exactos[0], ""

    simbolos = list(dict.fromkeys(a["symbol"] for a in acciones))
    if len(simbolos) == 1:
        return simbolos[0], ""
    if simbolos:
        return None, "Encontré varias acciones: " + ", ".join(simbolos) + ". Consulta el ticker específico."
    return None, "No encontré esa empresa. Intenta escribir un ticker bursátil."


def obtener_precio_accion(driver, consulta):
    """Consulta la última cotización disponible en Yahoo Finance.

    driver se conserva para que las dos habilidades tengan la misma interfaz.
    """
    import yfinance as yf

    empresa = extraer_empresa(consulta)
    if not empresa:
        return "Escribe una empresa o ticker, por ejemplo: precio Microsoft."

    try:
        ticker, mensaje = resolver_ticker(empresa, yf)
        if ticker is None:
            return mensaje

        accion = yf.Ticker(ticker)
        try:
            info = accion.fast_info
            precio = float(info["last_price"])
            divisa = info["currency"]
            if not math.isfinite(precio) or not divisa:
                raise ValueError("Cotización incompleta")
            etiqueta = "Último precio disponible"
        except Exception:
            historial = accion.history(period="5d", interval="1d", auto_adjust=False)
            cierres = historial["Close"].dropna()
            if cierres.empty:
                return f"No hay cotización disponible para {ticker}."
            precio = float(cierres.iloc[-1])
            if not math.isfinite(precio):
                return f"No hay cotización válida para {ticker}."
            divisa = accion.history_metadata.get("currency")
            if not divisa:
                return f"No se pudo identificar la divisa de {ticker}."
            fecha = cierres.index[-1].strftime("%Y-%m-%d")
            etiqueta = f"Último cierre disponible ({fecha})"

        return (
            f"{ticker} | {etiqueta}: {precio:,.2f} {divisa} "
            "(Yahoo Finance; puede tener retraso)."
        )
    except Exception:
        return f"No se pudo consultar la cotización de {empresa}. Verifica el nombre, ticker o conexión."
