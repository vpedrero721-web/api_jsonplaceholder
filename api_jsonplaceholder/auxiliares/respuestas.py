"""Utilidades compartidas por la capa de negocio (respuestas HTTP)."""
import functools

import requests

TIMEOUT_SEGUNDOS = 10


def es_exitosa(respuesta):
    """Una respuesta es exitosa si su código pertenece al rango 2xx."""
    return 200 <= respuesta.status_code < 300


def procesar_respuesta(respuesta):
    """Convierte una respuesta en la tupla (exito, codigo_http, datos)."""
    try:
        datos = respuesta.json()
    except ValueError:
        datos = respuesta.text
    return es_exitosa(respuesta), respuesta.status_code, datos


def manejar_errores_red(funcion):
    """Decorador: si falla la conexión devuelve (False, None, mensaje) en vez de romper."""

    @functools.wraps(funcion)
    def envoltura(*args, **kwargs):
        try:
            return funcion(*args, **kwargs)
        except requests.RequestException as error:
            return False, None, str(error)

    return envoltura
