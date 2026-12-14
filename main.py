"""Punto de entrada."""
from Presentación.menu_api import menu_principal

if __name__ == "__main__":
    try:
        menu_principal()
    except (EOFError, KeyboardInterrupt):
        print("\nAplicación finalizada.")
