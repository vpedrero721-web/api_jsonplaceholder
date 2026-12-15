"""Capa de negocio de álbumes: envía las solicitudes HTTP a JSONPlaceholder."""
import requests

from auxiliares.respuestas import TIMEOUT_SEGUNDOS, manejar_errores_red, procesar_respuesta
from auxiliares.urls import URL_ALBUMS


@manejar_errores_red
def obtener_albums():
    """GET /albums: devuelve (exito, codigo, lista)."""
    respuesta = requests.get(URL_ALBUMS, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def obtener_album_por_id(album_id):
    """GET /albums/{id}: devuelve (exito, codigo, objeto)."""
    respuesta = requests.get(f"{URL_ALBUMS}/{album_id}", timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def crear_album(datos):
    """POST /albums: crea un registro de prueba (la API responde 201)."""
    respuesta = requests.post(URL_ALBUMS, json=datos, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def actualizar_album(album_id, datos):
    """PUT /albums/{id}: reemplaza un registro de prueba."""
    respuesta = requests.put(f"{URL_ALBUMS}/{album_id}", json=datos, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def eliminar_album(album_id):
    """DELETE /albums/{id}: elimina un registro de prueba."""
    respuesta = requests.delete(f"{URL_ALBUMS}/{album_id}", timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)
