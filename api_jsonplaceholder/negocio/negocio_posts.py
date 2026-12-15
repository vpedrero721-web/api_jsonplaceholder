"""Capa de negocio de publicaciones: envía las solicitudes HTTP a JSONPlaceholder."""
import requests

from auxiliares.respuestas import TIMEOUT_SEGUNDOS, manejar_errores_red, procesar_respuesta
from auxiliares.urls import URL_POSTS


@manejar_errores_red
def obtener_posts():
    """GET /posts: devuelve (exito, codigo, lista)."""
    respuesta = requests.get(URL_POSTS, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def obtener_post_por_id(post_id):
    """GET /posts/{id}: devuelve (exito, codigo, objeto)."""
    respuesta = requests.get(f"{URL_POSTS}/{post_id}", timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def crear_post(datos):
    """POST /posts: crea un registro de prueba (la API responde 201)."""
    respuesta = requests.post(URL_POSTS, json=datos, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def actualizar_post(post_id, datos):
    """PUT /posts/{id}: reemplaza un registro de prueba."""
    respuesta = requests.put(f"{URL_POSTS}/{post_id}", json=datos, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def eliminar_post(post_id):
    """DELETE /posts/{id}: elimina un registro de prueba."""
    respuesta = requests.delete(f"{URL_POSTS}/{post_id}", timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)
