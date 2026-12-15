"""Capa de negocio de fotos: envía las solicitudes HTTP a JSONPlaceholder."""
import requests

from auxiliares.respuestas import TIMEOUT_SEGUNDOS, manejar_errores_red, procesar_respuesta
from auxiliares.urls import URL_PHOTOS


@manejar_errores_red
def obtener_photos():
    """GET /photos: devuelve (exito, codigo, lista)."""
    respuesta = requests.get(URL_PHOTOS, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def obtener_photo_por_id(photo_id):
    """GET /photos/{id}: devuelve (exito, codigo, objeto)."""
    respuesta = requests.get(f"{URL_PHOTOS}/{photo_id}", timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def crear_photo(datos):
    """POST /photos: crea un registro de prueba (la API responde 201)."""
    respuesta = requests.post(URL_PHOTOS, json=datos, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def actualizar_photo(photo_id, datos):
    """PUT /photos/{id}: reemplaza un registro de prueba."""
    respuesta = requests.put(f"{URL_PHOTOS}/{photo_id}", json=datos, timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)


@manejar_errores_red
def eliminar_photo(photo_id):
    """DELETE /photos/{id}: elimina un registro de prueba."""
    respuesta = requests.delete(f"{URL_PHOTOS}/{photo_id}", timeout=TIMEOUT_SEGUNDOS)
    return procesar_respuesta(respuesta)
