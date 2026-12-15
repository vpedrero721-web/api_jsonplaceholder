"""Punto de entrada de la aplicación API JSONPlaceholder."""
from presentación.menu_api import menu_principal


def main():
    try:
        menu_principal()
    except (KeyboardInterrupt, EOFError):
        print("\nAplicación finalizada.")


if __name__ == "__main__":
    main()
