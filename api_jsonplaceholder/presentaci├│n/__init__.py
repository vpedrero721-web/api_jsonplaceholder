"""Capa de presentación: interacción con el usuario."""
from presentación.presentacion_posts import (
    flujo_actualizar_post,
    flujo_crear_post,
    flujo_eliminar_post,
    mostrar_post_por_id,
    mostrar_posts,
)
from presentación.presentacion_comments import (
    flujo_actualizar_comment,
    flujo_crear_comment,
    flujo_eliminar_comment,
    mostrar_comment_por_id,
    mostrar_comments,
)
from presentación.presentacion_albums import (
    flujo_actualizar_album,
    flujo_crear_album,
    flujo_eliminar_album,
    mostrar_album_por_id,
    mostrar_albums,
)
from presentación.presentacion_photos import (
    flujo_actualizar_photo,
    flujo_crear_photo,
    flujo_eliminar_photo,
    mostrar_photo_por_id,
    mostrar_photos,
)
from presentación.presentacion_todos import (
    flujo_actualizar_todo,
    flujo_crear_todo,
    flujo_eliminar_todo,
    mostrar_todo_por_id,
    mostrar_todos,
)
from presentación.presentacion_users import (
    flujo_actualizar_user,
    flujo_crear_user,
    flujo_eliminar_user,
    mostrar_user_por_id,
    mostrar_users,
)
from presentación.menu_api import menu_principal
