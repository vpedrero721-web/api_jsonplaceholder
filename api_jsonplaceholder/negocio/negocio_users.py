"""Capa de negocio de usuarios: envía las solicitudes HTTP a JSONPlaceholder."""
import requests

from auxiliares.respuestas import TIMEOUT_SEGUNDOS, manejar_errores_red, procesar_respuesta
from auxiliares.urls import URL_USERS


@manejar_errores_red
def obtener_users():
    """GET /users: devuelve (exito, codigo, lista)."""
    respuesta = requests.get(URL_USERS, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def obtener_user_por_id(user_id):
    """GET /users/{id}: devuelve (exito, codigo, objeto)."""
    respuesta = requests.get(f"{URL_USERS}/{user_id}", timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def crear_user(datos):
    """POST /users: crea un registro de prueba (la API responde 201)."""
    respuesta = requests.post(URL_USERS, json=datos, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def actualizar_user(user_id, datos):
    """PUT /users/{id}: reemplaza un registro de prueba."""
    respuesta = requests.put(f"{URL_USERS}/{user_id}", json=datos, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def eliminar_user(user_id):
    """DELETE /users/{id}: elimina un registro de prueba."""
    respuesta = requests.delete(f"{URL_USERS}/{user_id}", timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)
