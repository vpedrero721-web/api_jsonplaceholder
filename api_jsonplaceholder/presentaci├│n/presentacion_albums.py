"""Capa de presentación de álbumes: solicita datos al usuario y muestra resultados."""
from auxiliares.utilidades import (
    mostrar_error,
    mostrar_objeto,
    mostrar_resultado,
    mostrar_tabla,
    pedir_entero,
    pedir_texto,
)
from negocio.negocio_albums import (
    actualizar_album,
    crear_album,
    eliminar_album,
    obtener_albums,
    obtener_album_por_id,
)

ID_MIN = 1
ID_MAX = 100
LIMITE_FILAS = None  # None = mostrar todos los registros
COLUMNAS = ["ID", "Usuario", "Título"]


def _fila(item):
    return [item.get("id"), item.get("userId"), item.get("title")]


def _pedir_id():
    return pedir_entero(f"ID - álbum ({ID_MIN}-{ID_MAX}): ", ID_MIN, ID_MAX)


def _pedir_datos_album():
    """Solicita los campos de álbum."""
    return {
        "userId": pedir_entero("userId (1-10): ", 1, 10),
        "title": pedir_texto("Título: "),
    }


def mostrar_albums():
    """GET (todos): consulta y muestra todos los registros."""
    exito, codigo, datos = obtener_albums()
    if not exito:
        mostrar_error(codigo, datos)
        return
    mostrar_tabla(COLUMNAS, [_fila(item) for item in datos], "Álbumes", LIMITE_FILAS)


def mostrar_album_por_id():
    """GET por ID: solicita un ID y muestra ese registro."""
    album_id = _pedir_id()
    exito, codigo, dato = obtener_album_por_id(album_id)
    if not exito:
        mostrar_error(codigo, dato)
        return
    print(f"\nÁlbum {album_id}:")
    mostrar_objeto(dato, 1)


def flujo_crear_album():
    """POST: solicita los datos y crea un registro de prueba."""
    datos = _pedir_datos_album()
    exito, codigo, respuesta = crear_album(datos)
    if exito:
        mostrar_resultado("creado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)


def flujo_actualizar_album():
    """PUT: solicita ID y datos, y actualiza un registro de prueba."""
    album_id = _pedir_id()
    datos = _pedir_datos_album()
    exito, codigo, respuesta = actualizar_album(album_id, datos)
    if exito:
        mostrar_resultado("actualizado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)


def flujo_eliminar_album():
    """DELETE: solicita el ID y elimina un registro de prueba."""
    album_id = _pedir_id()
    exito, codigo, respuesta = eliminar_album(album_id)
    if exito:
        mostrar_resultado("eliminado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)
