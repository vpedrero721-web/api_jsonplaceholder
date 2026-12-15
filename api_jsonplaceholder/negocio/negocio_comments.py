"""Capa de negocio de comentarios: envía las solicitudes HTTP a JSONPlaceholder."""
import requests

from auxiliares.respuestas import TIMEOUT_SEGUNDOS, manejar_errores_red, procesar_respuesta
from auxiliares.urls import URL_COMMENTS


@manejar_errores_red
def obtener_comments():
    """GET /comments: devuelve (exito, codigo, lista)."""
    respuesta = requests.get(URL_COMMENTS, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def obtener_comment_por_id(comment_id):
    """GET /comments/{id}: devuelve (exito, codigo, objeto)."""
    respuesta = requests.get(f"{URL_COMMENTS}/{comment_id}", timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def crear_comment(datos):
    """POST /comments: crea un registro de prueba (la API responde 201)."""
    respuesta = requests.post(URL_COMMENTS, json=datos, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def actualizar_comment(comment_id, datos):
    """PUT /comments/{id}: reemplaza un registro de prueba."""
    respuesta = requests.put(f"{URL_COMMENTS}/{comment_id}", json=datos, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def eliminar_comment(comment_id):
    """DELETE /comments/{id}: elimina un registro de prueba."""
    respuesta = requests.delete(f"{URL_COMMENTS}/{comment_id}", timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)
