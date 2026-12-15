"""Capa de presentación de tareas: solicita datos al usuario y muestra resultados."""
from auxiliares.utilidades import (
    mostrar_error,
    mostrar_objeto,
    mostrar_resultado,
    mostrar_tabla,
    pedir_booleano,
    pedir_entero,
    pedir_texto,
)
from negocio.negocio_todos import (
    actualizar_todo,
    crear_todo,
    eliminar_todo,
    obtener_todos,
    obtener_todo_por_id,
)

ID_MIN = 1
ID_MAX = 200
LIMITE_FILAS = None  # None = mostrar todos los registros
COLUMNAS = ["ID", "Usuario", "Título", "Completada"]


def _fila(item):
    return [item.get("id"), item.get("userId"), item.get("title"), "Sí" if item.get("completed") else "No"]


def _pedir_id():
    return pedir_entero(f"ID - tarea ({ID_MIN}-{ID_MAX}): ", ID_MIN, ID_MAX)


def _pedir_datos_todo():
    """Solicita los campos de tarea."""
    return {
        "userId": pedir_entero("userId (1-10): ", 1, 10),
        "title": pedir_texto("Título: "),
        "completed": pedir_booleano("¿Completada? (s/n): "),
    }


def mostrar_todos():
    """GET (todos): consulta y muestra todos los registros."""
    exito, codigo, datos = obtener_todos()
    if not exito:
        mostrar_error(codigo, datos)
        return
    mostrar_tabla(COLUMNAS, [_fila(item) for item in datos], "Tareas", LIMITE_FILAS)


def mostrar_todo_por_id():
    """GET por ID: solicita un ID y muestra ese registro."""
    todo_id = _pedir_id()
    exito, codigo, dato = obtener_todo_por_id(todo_id)
    if not exito:
        mostrar_error(codigo, dato)
        return
    print(f"\nTarea {todo_id}:")
    mostrar_objeto(dato, 1)


def flujo_crear_todo():
    """POST: solicita los datos y crea un registro de prueba."""
    datos = _pedir_datos_todo()
    exito, codigo, respuesta = crear_todo(datos)
    if exito:
        mostrar_resultado("creado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)


def flujo_actualizar_todo():
    """PUT: solicita ID y datos, y actualiza un registro de prueba."""
    todo_id = _pedir_id()
    datos = _pedir_datos_todo()
    exito, codigo, respuesta = actualizar_todo(todo_id, datos)
    if exito:
        mostrar_resultado("actualizado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)


def flujo_eliminar_todo():
    """DELETE: solicita el ID y elimina un registro de prueba."""
    todo_id = _pedir_id()
    exito, codigo, respuesta = eliminar_todo(todo_id)
    if exito:
        mostrar_resultado("eliminado", codigo, respuesta)
    else:
        mostrar_error(codigo, respuesta)
