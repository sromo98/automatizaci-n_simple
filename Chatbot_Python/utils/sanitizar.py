import unicodedata


def sanitizar(texto):
    """Convierte el texto a minúsculas, sin tildes, ñ ni diéresis."""
    texto = unicodedata.normalize("NFD", texto.lower())
    return "".join(
        caracter for caracter in texto
        if not unicodedata.combining(caracter)
    )
