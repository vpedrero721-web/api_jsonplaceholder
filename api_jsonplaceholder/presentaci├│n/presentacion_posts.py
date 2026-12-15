"""Capa de presentación de publicaciones: solicita datos al usuario y muestra resultados."""
from auxiliares.utilidades import (
    mostrar_error,
    mostrar_objeto,
    mostrar_resultado,
    mostrar_tabla,
    pedir_entero,
    pedir_texto,
)
from negocio.negocio_posts import (
    actualizar_post,
    crear_post,
    eliminar_post,
    obtener_posts,
    obtener_post_por_id,
)

ID_MIN = 1
ID_MAX = 100
LIMITE_FILAS = None  # None = mostrar todos los registros
COLUMNAS = ["ID", "Usuario", "Título", "Contenido"]


def _fila(item):
    return [item.get("id"), item.get("userId"), item.get("title"), item.get("body")]


def _pedir_id():
    return pedir_entero(f"ID - publicación ({ID_MIN}-{ID_MAX}): ", ID_MIN, ID_MAX)


def _pedir_datos_post():
    """Solicita los campos de publicación."""
    return {
        "userId": pedir_entero("userId (1-10): ", 1, 10),
        "title": pedir_texto("Título: "),
        "body": pedir_texto("Contenido: "),
    }


def mostrar_posts():
    """GET (todos): consulta y muestra todos los registros."""
    exito, codigo, datos = obtener_posts()
    if not exito:
        mostrar_error(codigo, datos)
        return
    mostrar_tabla(COLUMNAS, [_fila(item) for item in datos], "Publicaciones", LIMITE_FILAS)


def mostrar_post_por_id():
    """GET por ID: solicita un ID y muestra ese registro."""
    post_id = _pedir_id()
    exito, codigo, dato = obtener_post_por_id(post_id)
    if not exito:
        mostrar_error(codigo, dato)
        return
    print(f"\nPublicación {post_id}:")
    mostrar_objeto(dato, 1)


def flujo_crear_post():
    """POST: solicita los datos y crea un registro de prueba."""
    datos = _pedir_datos_post()
    exito, codigo, respuesta = crear_post(datos)
    if exito:
        mostrar_resultado("creado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)


def flujo_actualizar_post():
    """PUT: solicita ID y datos, y actualiza un registro de prueba."""
    post_id = _pedir_id()
    datos = _pedir_datos_post()
    exito, codigo, respuesta = actualizar_post(post_id, datos)
    if exito:
        mostrar_resultado("actualizado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)


def flujo_eliminar_post():
    """DELETE: solicita el ID y elimina un registro de prueba."""
    post_id = _pedir_id()
    exito, codigo, respuesta = eliminar_post(post_id)
    if exito:
        mostrar_resultado("eliminado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)
