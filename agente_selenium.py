"""Punto de entrada alternativo solicitado en la estructura del proyecto."""
import argparse
from main import main

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Asistente con Selenium")
    parser.add_argument("--visible", action="store_true", help="Muestra Chrome")
    args = parser.parse_args()
    main(args.visible)
