# app/domain/entities/inscripcion.py
from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal

from app.domain.entities.curso import Curso
from app.domain.entities.feligres import Feligres

ESTADO_INSCRIPCION_CHOICES = [
    "pendiente",
    "confirmada",
    "en_curso",
    "aprobada",
    "cancelada",
]


@dataclass
class DetalleInscripcion:
    id: int | None
    inscripcion_id: int | None
    curso_id: int
    cantidad: int
    arancel_unitario: Decimal
    curso: Curso | None = None

    @property
    def subtotal(self) -> Decimal:
        return self.arancel_unitario * self.cantidad


@dataclass
class Inscripcion:
    id: int | None
    feligres_id: int
    estado: str = "pendiente"
    monto_total: Decimal = Decimal("0")
    creado_en: datetime | None = None
    actualizado_en: datetime | None = None
    feligres: Feligres | None = None
    detalles: list[DetalleInscripcion] = field(default_factory=list)

    @property
    def num_detalles(self) -> int:
        return len(self.detalles)

    def recalcular_monto_total(self) -> None:
        """Regla de negocio: el monto total SIEMPRE se deriva de los detalles,
        nunca se acepta un total enviado por el cliente."""
        self.monto_total = sum(
            (detalle.arancel_unitario * detalle.cantidad for detalle in self.detalles),
            Decimal("0"),
        )

    def buscar_detalle_por_curso(self, curso_id: int) -> DetalleInscripcion | None:
        return next(
            (detalle for detalle in self.detalles if detalle.curso_id == curso_id),
            None,
        )