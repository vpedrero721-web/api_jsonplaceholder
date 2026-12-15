"""Pruebas con respuestas simuladas (no requieren conexión a internet)."""
import importlib
import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import MagicMock, patch

import requests

from auxiliares.respuestas import es_exitosa

GRUPOS = [
    ("posts", "post"), ("comments", "comment"), ("albums", "album"),
    ("photos", "photo"), ("todos", "todo"), ("users", "user"),
]


def respuesta_falsa(codigo, cuerpo):
    resp = MagicMock()
    resp.status_code = codigo
    resp.json.return_value = cuerpo
    return resp


class PruebasRespuestas(unittest.TestCase):
    def test_rango_2xx(self):
        self.assertTrue(es_exitosa(respuesta_falsa(200, {})))
        self.assertTrue(es_exitosa(respuesta_falsa(201, {})))
        self.assertFalse(es_exitosa(respuesta_falsa(404, {})))
        self.assertFalse(es_exitosa(respuesta_falsa(300, {})))


class PruebasNegocio(unittest.TestCase):
    def test_crud_de_cada_grupo(self):
        for nombre, sing in GRUPOS:
            modulo = importlib.import_module(f"negocio.negocio_{nombre}")
            with self.subTest(grupo=nombre):
                with patch("requests.get", return_value=respuesta_falsa(200, [{"id": 1}])):
                    self.assertEqual(getattr(modulo, f"obtener_{nombre}")(), (True, 200, [{"id": 1}]))
                with patch("requests.get", return_value=respuesta_falsa(200, {"id": 3})) as g:
                    self.assertTrue(getattr(modulo, f"obtener_{sing}_por_id")(3)[0])
                    self.assertTrue(g.call_args[0][0].endswith(f"/{nombre}/3"))
                with patch("requests.post", return_value=respuesta_falsa(201, {"id": 101})):
                    self.assertEqual(getattr(modulo, f"crear_{sing}")({"a": 1})[:2], (True, 201))
                with patch("requests.put", return_value=respuesta_falsa(200, {"id": 3})):
                    self.assertEqual(getattr(modulo, f"actualizar_{sing}")(3, {"a": 1})[:2], (True, 200))
                with patch("requests.delete", return_value=respuesta_falsa(200, {})):
                    self.assertEqual(getattr(modulo, f"eliminar_{sing}")(3)[:2], (True, 200))

    def test_codigo_de_error_no_es_exito(self):
        from negocio.negocio_posts import obtener_post_por_id
        with patch("requests.get", return_value=respuesta_falsa(404, {})):
            self.assertEqual(obtener_post_por_id(999), (False, 404, {}))

    def test_error_de_red_no_rompe(self):
        from negocio.negocio_todos import obtener_todos
        with patch("requests.get", side_effect=requests.ConnectionError("sin red")):
            exito, codigo, detalle = obtener_todos()
        self.assertFalse(exito)
        self.assertIsNone(codigo)
        self.assertIn("sin red", detalle)


class PruebasPresentacion(unittest.TestCase):
    def ejecutar(self, funcion, entradas):
        salida = io.StringIO()
        with patch("builtins.input", side_effect=entradas), redirect_stdout(salida):
            funcion()
        return salida.getvalue()

    def test_id_invalido_se_vuelve_a_pedir(self):
        from presentación.presentacion_posts import mostrar_post_por_id
        with patch("requests.get", return_value=respuesta_falsa(200, {"id": 7, "title": "t"})):
            texto = self.ejecutar(mostrar_post_por_id, ["abc", "0", "101", "7"])
        self.assertIn("número entero", texto)
        self.assertIn("entre 1 y 100", texto)
        self.assertIn("title: t", texto)

    def test_crear_todo_con_booleano(self):
        from presentación.presentacion_todos import flujo_crear_todo
        with patch("requests.post", return_value=respuesta_falsa(201, {"id": 201})) as p:
            self.ejecutar(flujo_crear_todo, ["1", "Estudiar", "x", "s"])
        self.assertEqual(p.call_args.kwargs["json"], {"userId": 1, "title": "Estudiar", "completed": True})

    def test_crear_usuario_con_objetos_anidados(self):
        from presentación.presentacion_users import flujo_crear_user
        entradas = ["Ana", "ana", "mal", "ana@mail.com", "123", "ana.cl", "Calle 1", "Temuco", "ACME"]
        with patch("requests.post", return_value=respuesta_falsa(201, {"id": 11})) as p:
            self.ejecutar(flujo_crear_user, entradas)
        datos = p.call_args.kwargs["json"]
        self.assertEqual(datos["address"], {"street": "Calle 1", "city": "Temuco"})
        self.assertEqual(datos["company"], {"name": "ACME"})

    def test_error_http_se_informa(self):
        from presentación.presentacion_albums import flujo_eliminar_album
        with patch("requests.delete", return_value=respuesta_falsa(500, {})):
            texto = self.ejecutar(flujo_eliminar_album, ["5"])
        self.assertIn("HTTP 500", texto)

    def test_tablas_de_todos_los_grupos(self):
        datos = {
            "posts": {"id": 1, "userId": 1, "title": "t", "body": "b"},
            "comments": {"id": 1, "postId": 1, "name": "n", "email": "e@e.cl", "body": "b"},
            "albums": {"id": 1, "userId": 1, "title": "t"},
            "photos": {"id": 1, "albumId": 1, "title": "t", "url": "u", "thumbnailUrl": "m"},
            "todos": {"id": 1, "userId": 1, "title": "t", "completed": False},
            "users": {"id": 1, "name": "n", "username": "u", "email": "e", "phone": "p",
                      "address": {"city": "c"}, "company": {"name": "x"}},
        }
        for nombre, _ in GRUPOS:
            modulo = importlib.import_module(f"presentación.presentacion_{nombre}")
            with self.subTest(grupo=nombre), patch("requests.get", return_value=respuesta_falsa(200, [datos[nombre]])):
                texto = self.ejecutar(getattr(modulo, f"mostrar_{nombre}"), [])
                self.assertIn("ID", texto)

    def test_menu_principal_abre_submenu_y_sale(self):
        from presentación.menu_api import menu_principal
        with patch("requests.get", return_value=respuesta_falsa(200, [{"id": 1, "userId": 1, "title": "t", "body": "b"}])):
            texto = self.ejecutar(menu_principal, ["1", "1", "6", "7"])
        self.assertIn("=== POSTS ===", texto)
        self.assertIn("Hasta luego.", texto)


if __name__ == "__main__":
    unittest.main()
