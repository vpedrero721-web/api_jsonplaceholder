"""Capa de presentación de usuarios: solicita datos al usuario y muestra resultados."""
from auxiliares.utilidades import (
    mostrar_error,
    mostrar_objeto,
    mostrar_resultado,
    mostrar_tabla,
    pedir_email,
    pedir_entero,
    pedir_texto,
)
from negocio.negocio_users import (
    actualizar_user,
    crear_user,
    eliminar_user,
    obtener_users,
    obtener_user_por_id,
)

ID_MIN = 1
ID_MAX = 10
LIMITE_FILAS = None  # None = mostrar todos los registros
COLUMNAS = ["ID", "Nombre", "Usuario", "Email", "Teléfono", "Ciudad", "Empresa"]


def _fila(item):
    return [
        item.get("id"),
        item.get("name"),
        item.get("username"),
        item.get("email"),
        item.get("phone"),
        (item.get("address") or {}).get("city"),
        (item.get("company") or {}).get("name"),
    ]


def _pedir_id():
    return pedir_entero(f"ID - usuario ({ID_MIN}-{ID_MAX}): ", ID_MIN, ID_MAX)


def _pedir_datos_user():
    """Solicita los campos de usuario."""
    return {
        "name": pedir_texto("Nombre completo: "),
        "username": pedir_texto("Nombre de usuario: "),
        "email": pedir_email("Email: "),
        "phone": pedir_texto("Teléfono: "),
        "website": pedir_texto("Sitio web: "),
        # address y company son objetos anidados
        "address": {
            "street": pedir_texto("Calle: "),
            "city": pedir_texto("Ciudad: "),
        },
        "company": {
            "name": pedir_texto("Empresa: "),
        },
    }


def mostrar_users():
    """GET (todos): consulta y muestra todos los registros."""
    exito, codigo, datos = obtener_users()
    if not exito:
        mostrar_error(codigo, datos)
        return
    mostrar_tabla(COLUMNAS, [_fila(item) for item in datos], "Usuarios", LIMITE_FILAS)


def mostrar_user_por_id():
    """GET por ID: solicita un ID y muestra ese registro."""
    user_id = _pedir_id()
    exito, codigo, dato = obtener_user_por_id(user_id)
    if not exito:
        mostrar_error(codigo, dato)
        return
    print(f"\nUsuario {user_id}:")
    mostrar_objeto(dato, 1)


def flujo_crear_user():
    """POST: solicita los datos y crea un registro de prueba."""
    datos = _pedir_datos_user()
    exito, codigo, respuesta = crear_user(datos)
    if exito:
        mostrar_resultado("creado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)


def flujo_actualizar_user():
    """PUT: solicita ID y datos, y actualiza un registro de prueba."""
    user_id = _pedir_id()
    datos = _pedir_datos_user()
    exito, codigo, respuesta = actualizar_user(user_id, datos)
    if exito:
        mostrar_resultado("actualizado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)


def flujo_eliminar_user():
    """DELETE: solicita el ID y elimina un registro de prueba."""
    user_id = _pedir_id()
    exito, codigo, respuesta = eliminar_user(user_id)
    if exito:
        mostrar_resultado("eliminado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)
