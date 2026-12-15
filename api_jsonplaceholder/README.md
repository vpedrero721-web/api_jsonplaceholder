# Proyecto: API JSONPlaceholder

Aplicación de consola en Python que consume [JSONPlaceholder](https://jsonplaceholder.typicode.com/)
y permite practicar solicitudes HTTP (GET, POST, PUT y DELETE) sobre seis grupos de datos:
`posts`, `comments`, `albums`, `photos`, `todos` y `users`.

## Ejecución

```bash
python -m pip install -r requirements.txt
python main.py
```

## Estructura

| Carpeta / archivo | Responsabilidad |
|---|---|
| `auxiliares/urls.py` | URLs de los recursos de la API |
| `auxiliares/menus.py` | Opciones numéricas de los menús |
| `auxiliares/respuestas.py` | Validación 2xx, manejo de errores de red |
| `auxiliares/utilidades.py` | Entradas validadas y salidas (tablas, mensajes) |
| `negocio/negocio_<grupo>.py` | Solicitudes HTTP con `requests` y procesamiento de respuestas |
| `presentación/presentacion_<grupo>.py` | Solicita datos al usuario y muestra resultados |
| `presentación/menu_api.py` | Menú principal y submenús |
| `main.py` | Inicio de la aplicación |

## Operaciones por grupo

| Opción | Método | Operación |
|---|---|---|
| 1 | GET | Consulta todos los registros |
| 2 | GET | Consulta un registro por ID |
| 3 | POST | Crea un registro de prueba |
| 4 | PUT | Actualiza un registro de prueba |
| 5 | DELETE | Elimina un registro de prueba |
| 6 | — | Vuelve al menú principal |

Una respuesta es exitosa si `200 <= status_code < 300`. JSONPlaceholder no guarda los cambios de
POST, PUT y DELETE: devuelve respuestas de ejemplo.

## Pruebas

```bash
python -m unittest discover -s tests -v
```
