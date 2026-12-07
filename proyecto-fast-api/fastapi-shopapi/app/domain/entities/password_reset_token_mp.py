# app/domain/entities/token_confirmacion_inscripcion.py
from dataclasses import dataclass
from datetime import datetime


@dataclass
class TokenConfirmacionInscripcion:
    id: int | None
    feligres_id: int
    codigo_hash: str
    expira_en: datetime
    creado_en: datetime | None = None
    usado_en: datetime | None = None

    def es_valido(self, ahora: datetime) -> bool:
        return self.usado_en is None and self.expira_en > ahora