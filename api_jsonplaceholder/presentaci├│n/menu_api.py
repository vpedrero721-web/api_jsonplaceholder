"""Menú principal y submenús de la aplicación."""
from auxiliares.menus import MENU_PRINCIPAL, OPCION_SALIR, OPCION_VOLVER, OPCIONES_SUBMENU
from auxiliares.utilidades import pedir_entero
from presentación.presentacion_posts import (
    flujo_actualizar_post,
    flujo_crear_post,
    flujo_eliminar_post,
    mostrar_post_por_id,
    mostrar_posts,
)
from presentación.presentacion_comments import (
    flujo_actualizar_comment,
    flujo_crear_comment,
    flujo_eliminar_comment,
    mostrar_comment_por_id,
    mostrar_comments,
)
from presentación.presentacion_albums import (
    flujo_actualizar_album,
    flujo_crear_album,
    flujo_eliminar_album,
    mostrar_album_por_id,
    mostrar_albums,
)
from presentación.presentacion_photos import (
    flujo_actualizar_photo,
    flujo_crear_photo,
    flujo_eliminar_photo,
    mostrar_photo_por_id,
    mostrar_photos,
)
from presentación.presentacion_todos import (
    flujo_actualizar_todo,
    flujo_crear_todo,
    flujo_eliminar_todo,
    mostrar_todo_por_id,
    mostrar_todos,
)
from presentación.presentacion_users import (
    flujo_actualizar_user,
    flujo_crear_user,
    flujo_eliminar_user,
    mostrar_user_por_id,
    mostrar_users,
)


def _ejecutar_submenu(titulo, acciones):
    """Muestra un submenú CRUD y ejecuta la acción elegida hasta que el usuario vuelva."""
    while True:
        print(f"\n=== {titulo.upper()} ===")
        for numero, texto in OPCIONES_SUBMENU.items():
            print(f"{numero}. {texto}")
        opcion = pedir_entero("Seleccione una opción: ", 1, len(OPCIONES_SUBMENU))
        if opcion == OPCION_VOLVER:
            return
        acciones[opcion]()


def menu_posts():
    _ejecutar_submenu(
        "posts",
        {
            1: mostrar_posts,
            2: mostrar_post_por_id,
            3: flujo_crear_post,
            4: flujo_actualizar_post,
            5: flujo_eliminar_post,
        },
    )


def menu_comments():
    _ejecutar_submenu(
        "comments",
        {
            1: mostrar_comments,
            2: mostrar_comment_por_id,
            3: flujo_crear_comment,
            4: flujo_actualizar_comment,
            5: flujo_eliminar_comment,
        },
    )


def menu_albums():
    _ejecutar_submenu(
        "albums",
        {
            1: mostrar_albums,
            2: mostrar_album_por_id,
            3: flujo_crear_album,
            4: flujo_actualizar_album,
            5: flujo_eliminar_album,
        },
    )


def menu_photos():
    _ejecutar_submenu(
        "photos",
        {
            1: mostrar_photos,
            2: mostrar_photo_por_id,
            3: flujo_crear_photo,
            4: flujo_actualizar_photo,
            5: flujo_eliminar_photo,
        },
    )


def menu_todos():
    _ejecutar_submenu(
        "todos",
        {
            1: mostrar_todos,
            2: mostrar_todo_por_id,
            3: flujo_crear_todo,
            4: flujo_actualizar_todo,
            5: flujo_eliminar_todo,
        },
    )


def menu_users():
    _ejecutar_submenu(
        "users",
        {
            1: mostrar_users,
            2: mostrar_user_por_id,
            3: flujo_crear_user,
            4: flujo_actualizar_user,
            5: flujo_eliminar_user,
        },
    )


SUBMENUS = {
    1: menu_posts,
    2: menu_comments,
    3: menu_albums,
    4: menu_photos,
    5: menu_todos,
    6: menu_users,
}


def menu_principal():
    """Bucle del menú principal: abre el submenú del grupo elegido."""
    while True:
        print("\n=== API JSONPLACEHOLDER ===")
        for numero, nombre in MENU_PRINCIPAL.items():
            print(f"{numero}. {nombre}")
        print(f"{OPCION_SALIR}. Salir")
        opcion = pedir_entero("Seleccione un grupo: ", 1, OPCION_SALIR)
        if opcion == OPCION_SALIR:
            print("Hasta luego.")
            return
        SUBMENUS[opcion]()
