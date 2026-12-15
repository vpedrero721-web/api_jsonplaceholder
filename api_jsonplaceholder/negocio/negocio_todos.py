"""Capa de negocio de tareas: envía las solicitudes HTTP a JSONPlaceholder."""
import requests

from auxiliares.respuestas import TIMEOUT_SEGUNDOS, manejar_errores_red, procesar_respuesta
from auxiliares.urls import URL_TODOS


@manejar_errores_red
def obtener_todos():
    """GET /todos: devuelve (exito, codigo, lista)."""
    respuesta = requests.get(URL_TODOS, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def obtener_todo_por_id(todo_id):
    """GET /todos/{id}: devuelve (exito, codigo, objeto)."""
    respuesta = requests.get(f"{URL_TODOS}/{todo_id}", timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def crear_todo(datos):
    """POST /todos: crea un registro de prueba (la API responde 201)."""
    respuesta = requests.post(URL_TODOS, json=datos, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def actualizar_todo(todo_id, datos):
    """PUT /todos/{id}: reemplaza un registro de prueba."""
    respuesta = requests.put(f"{URL_TODOS}/{todo_id}", json=datos, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def eliminar_todo(todo_id):
    """DELETE /todos/{id}: elimina un registro de prueba."""
    respuesta = requests.delete(f"{URL_TODOS}/{todo_id}", timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)
