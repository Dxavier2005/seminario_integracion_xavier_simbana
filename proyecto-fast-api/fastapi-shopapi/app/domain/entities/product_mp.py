# app/domain/entities/curso_sacramento.py
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from app.domain.entities.categoria_sacramento import CategoriaSacramento

TASA_IMPUESTO = Decimal("0.15")


@dataclass
class CursoSacramento:
    id: int | None
    nombre: str
    arancel: Decimal
    categoria_id: int
    descripcion: str = ""
    cupos_disponibles: int = 0
    esta_activo: bool = True
    imagen: str | None = None
    categoria: CategoriaSacramento | None = None
    creado_en: datetime | None = None
    actualizado_en: datetime | None = None

    @property
    def arancel_con_impuesto(self) -> Decimal:
        """Regla de negocio: impuesto del 15 % sobre el arancel base."""
        return (self.arancel * (Decimal("1") + TASA_IMPUESTO)).quantize(Decimal("0.01"))

    @property
    def tiene_cupos(self) -> bool:
        return self.cupos_disponibles > 0