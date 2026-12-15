"""Capa de negocio: procesamiento de datos y solicitudes HTTP."""
from negocio.negocio_posts import (
    actualizar_post,
    crear_post,
    eliminar_post,
    obtener_posts,
    obtener_post_por_id,
)
from negocio.negocio_comments import (
    actualizar_comment,
    crear_comment,
    eliminar_comment,
    obtener_comments,
    obtener_comment_por_id,
)
from negocio.negocio_albums import (
    actualizar_album,
    crear_album,
    eliminar_album,
    obtener_albums,
    obtener_album_por_id,
)
from negocio.negocio_photos import (
    actualizar_photo,
    crear_photo,
    eliminar_photo,
    obtener_photos,
    obtener_photo_por_id,
)
from negocio.negocio_todos import (
    actualizar_todo,
    crear_todo,
    eliminar_todo,
    obtener_todos,
    obtener_todo_por_id,
)
from negocio.negocio_users import (
    actualizar_user,
    crear_user,
    eliminar_user,
    obtener_users,
    obtener_user_por_id,
)
