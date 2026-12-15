"""Capa de presentación de fotos: solicita datos al usuario y muestra resultados."""
from auxiliares.utilidades import (
    mostrar_error,
    mostrar_objeto,
    mostrar_resultado,
    mostrar_tabla,
    pedir_entero,
    pedir_texto,
)
from negocio.negocio_photos import (
    actualizar_photo,
    crear_photo,
    eliminar_photo,
    obtener_photos,
    obtener_photo_por_id,
)

ID_MIN = 1
ID_MAX = 5000
LIMITE_FILAS = 50  # None = mostrar todos los registros
COLUMNAS = ["ID", "Álbum", "Título", "URL", "Miniatura"]


def _fila(item):
    return [item.get("id"), item.get("albumId"), item.get("title"), item.get("url"), item.get("thumbnailUrl")]


def _pedir_id():
    return pedir_entero(f"ID - foto ({ID_MIN}-{ID_MAX}): ", ID_MIN, ID_MAX)


def _pedir_datos_photo():
    """Solicita los campos de foto."""
    return {
        "albumId": pedir_entero("albumId (1-100): ", 1, 100),
        "title": pedir_texto("Título: "),
        "url": pedir_texto("URL de la imagen: "),
        "thumbnailUrl": pedir_texto("URL de la miniatura: "),
    }


def mostrar_photos():
    """GET (todos): consulta y muestra todos los registros."""
    exito, codigo, datos = obtener_photos()
    if not exito:
        mostrar_error(codigo, datos)
        return
    mostrar_tabla(COLUMNAS, [_fila(item) for item in datos], "Fotos", LIMITE_FILAS)


def mostrar_photo_por_id():
    """GET por ID: solicita un ID y muestra ese registro."""
    photo_id = _pedir_id()
    exito, codigo, dato = obtener_photo_por_id(photo_id)
    if not exito:
        mostrar_error(codigo, dato)
        return
    print(f"\nFoto {photo_id}:")
    mostrar_objeto(dato, 1)


def flujo_crear_photo():
    """POST: solicita los datos y crea un registro de prueba."""
    datos = _pedir_datos_photo()
    exito, codigo, respuesta = crear_photo(datos)
    if exito:
        mostrar_resultado("creado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)


def flujo_actualizar_photo():
    """PUT: solicita ID y datos, y actualiza un registro de prueba."""
    photo_id = _pedir_id()
    datos = _pedir_datos_photo()
    exito, codigo, respuesta = actualizar_photo(photo_id, datos)
    if exito:
        mostrar_resultado("actualizado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)


def flujo_eliminar_photo():
    """DELETE: solicita el ID y elimina un registro de prueba."""
    photo_id = _pedir_id()
    exito, codigo, respuesta = eliminar_photo(photo_id)
    if exito:
        mostrar_resultado("eliminado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)
