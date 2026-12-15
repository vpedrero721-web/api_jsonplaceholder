"""Opciones numéricas de los menús de la aplicación."""

MENU_PRINCIPAL = {
    1: "posts",
    2: "comments",
    3: "albums",
    4: "photos",
    5: "todos",
    6: "users",
}

# La opción para salir es siempre la siguiente a la última del menú principal.
OPCION_SALIR = len(MENU_PRINCIPAL) + 1

OPCIONES_SUBMENU = {
    1: "GET - Consultar todos",
    2: "GET - Consultar por ID",
    3: "POST - Crear",
    4: "PUT - Actualizar",
    5: "DELETE - Eliminar",
    6: "Volver al menú principal",
}

OPCION_VOLVER = 6
