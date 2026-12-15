"""Capa de presentación de comentarios: solicita datos al usuario y muestra resultados."""
from auxiliares.utilidades import (
    mostrar_error,
    mostrar_objeto,
    mostrar_resultado,
    mostrar_tabla,
    pedir_email,
    pedir_entero,
    pedir_texto,
)
from negocio.negocio_comments import (
    actualizar_comment,
    crear_comment,
    eliminar_comment,
    obtener_comments,
    obtener_comment_por_id,
)

ID_MIN = 1
ID_MAX = 500
LIMITE_FILAS = None  # None = mostrar todos los registros
COLUMNAS = ["ID", "Post", "Nombre", "Email", "Contenido"]


def _fila(item):
    return [item.get("id"), item.get("postId"), item.get("name"), item.get("email"), item.get("body")]


def _pedir_id():
    return pedir_entero(f"ID - comentario ({ID_MIN}-{ID_MAX}): ", ID_MIN, ID_MAX)


def _pedir_datos_comment():
    """Solicita los campos de comentario."""
    return {
        "postId": pedir_entero("postId (1-100): ", 1, 100),
        "name": pedir_texto("Nombre: "),
        "email": pedir_email("Email: "),
        "body": pedir_texto("Contenido: "),
    }


def mostrar_comments():
    """GET (todos): consulta y muestra todos los registros."""
    exito, codigo, datos = obtener_comments()
    if not exito:
        mostrar_error(codigo, datos)
        return
    mostrar_tabla(COLUMNAS, [_fila(item) for item in datos], "Comentarios", LIMITE_FILAS)


def mostrar_comment_por_id():
    """GET por ID: solicita un ID y muestra ese registro."""
    comment_id = _pedir_id()
    exito, codigo, dato = obtener_comment_por_id(comment_id)
    if not exito:
        mostrar_error(codigo, dato)
        return
    print(f"\nComentario {comment_id}:")
    mostrar_objeto(dato, 1)


def flujo_crear_comment():
    """POST: solicita los datos y crea un registro de prueba."""
    datos = _pedir_datos_comment()
    exito, codigo, respuesta = crear_comment(datos)
    if exito:
        mostrar_resultado("creado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)


def flujo_actualizar_comment():
    """PUT: solicita ID y datos, y actualiza un registro de prueba."""
    comment_id = _pedir_id()
    datos = _pedir_datos_comment()
    exito, codigo, respuesta = actualizar_comment(comment_id, datos)
    if exito:
        mostrar_resultado("actualizado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)


def flujo_eliminar_comment():
    """DELETE: solicita el ID y elimina un registro de prueba."""
    comment_id = _pedir_id()
    exito, codigo, respuesta = eliminar_comment(comment_id)
    if exito:
        mostrar_resultado("eliminado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)
