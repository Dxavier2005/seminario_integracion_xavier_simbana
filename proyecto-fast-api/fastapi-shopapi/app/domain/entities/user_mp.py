# app/domain/entities/usuario_parroquial.py
from dataclasses import dataclass
from datetime import datetime


@dataclass
class UsuarioParroquial:
    """Entidad de dominio. No sabe nada de SQLAlchemy, Pydantic ni de dónde
    se sirven los archivos de media — eso es un detalle de infraestructura
    (ver `app/presentation/api/mappers.py`), no una regla de negocio.
    """

    id: int | None
    nombre_usuario: str
    correo: str
    contrasena_hash: str
    nombres: str = ""
    apellidos: str = ""
    es_catequista_o_admin: bool = False
    esta_activo: bool = True
    fecha_registro: datetime | None = None
    foto_perfil: str | None = None