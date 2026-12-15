# Proyecto: API JSONPlaceholder

**Autor:** Valentina Pedrero Ríos

Aplicación de consola en Python que consume [JSONPlaceholder](https://jsonplaceholder.typicode.com/),
una API pública de prueba, y permite practicar solicitudes HTTP (GET, POST, PUT y DELETE) sobre seis
grupos de datos: `posts`, `comments`, `albums`, `photos`, `todos` y `users`.

## Requisitos

- Python 3.8 o superior
- Librerías `requests` y `prettytable`

## Instalación y ejecución

```bash
git clone https://github.com/TU_USUARIO/NOMBRE_DEL_REPO.git
cd NOMBRE_DEL_REPO
python -m pip install -r requirements.txt
python main.py
```

## Estructura del proyecto

| Carpeta / archivo | Responsabilidad |
|---|---|
| `auxiliares/urls.py` | URLs de los recursos de la API |
| `auxiliares/menus.py` | Opciones numéricas de los menús |
| `auxiliares/respuestas.py` | Validación 2xx y manejo de errores de red |
| `auxiliares/utilidades.py` | Entradas validadas y salidas (tablas, mensajes) |
| `negocio/negocio_<grupo>.py` | Solicitudes HTTP con `requests` y procesamiento de respuestas |
| `presentación/presentacion_<grupo>.py` | Solicita datos al usuario y muestra resultados |
| `presentación/menu_api.py` | Menú principal y submenús |
| `main.py` | Inicio de la aplicación |

## Operaciones disponibles

Cada grupo tiene el mismo submenú:

| Opción | Método | Operación |
|---|---|---|
| 1 | GET | Consulta todos los registros |
| 2 | GET | Consulta un registro por ID |
| 3 | POST | Crea un registro de prueba |
| 4 | PUT | Actualiza un registro de prueba |
| 5 | DELETE | Elimina un registro de prueba |
| 6 | — | Vuelve al menú principal |

## Notas

- Una respuesta se considera exitosa si `200 <= status_code < 300`.
- JSONPlaceholder es una API de demostración: POST, PUT y DELETE devuelven respuestas de ejemplo,
  pero los cambios no se guardan de forma permanente.
- En `users`, los campos `address` y `company` son objetos anidados.
- En `photos`, la consulta general muestra solo los primeros 50 registros de los 5000 disponibles.

## Pruebas

```bash
python -m unittest discover -s tests -v
```
