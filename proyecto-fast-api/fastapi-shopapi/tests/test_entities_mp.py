# tests/test_entities.py
from decimal import Decimal

from app.domain.entities.curso_sacramento import CursoSacramento
from app.domain.entities.inscripcion import DetalleInscripcion, Inscripcion


def test_curso_sacramento_arancel_con_impuesto():
    curso = CursoSacramento(
        id=1,
        nombre="Catequesis Primera Comunión",
        arancel=Decimal("10.00"),
        categoria_id=1,
    )
    assert curso.arancel_con_impuesto == Decimal("11.50")


def test_curso_sacramento_tiene_cupos():
    assert (
        CursoSacramento(
            id=1,
            nombre="Bautismo",
            arancel=Decimal("1"),
            categoria_id=1,
            cupos_disponibles=0,
        ).tiene_cupos
        is False
    )
    assert (
        CursoSacramento(
            id=1,
            nombre="Confirmación",
            arancel=Decimal("1"),
            categoria_id=1,
            cupos_disponibles=5,
        ).tiene_cupos
        is True
    )


def test_inscripcion_recalcular_monto_total_suma_detalles():
    inscripcion = Inscripcion(id=1, feligres_id=1)
    inscripcion.detalles = [
        DetalleInscripcion(
            id=1,
            inscripcion_id=1,
            curso_id=1,
            cantidad=2,
            arancel_unitario=Decimal("10.00"),
        ),
        DetalleInscripcion(
            id=2,
            inscripcion_id=1,
            curso_id=2,
            cantidad=1,
            arancel_unitario=Decimal("5.50"),
        ),
    ]
    inscripcion.recalcular_monto_total()
    assert inscripcion.monto_total == Decimal("25.50")
    assert inscripcion.num_detalles == 2


def test_inscripcion_buscar_detalle_por_curso():
    inscripcion = Inscripcion(id=1, feligres_id=1)
    detalle = DetalleInscripcion(
        id=1,
        inscripcion_id=1,
        curso_id=42,
        cantidad=1,
        arancel_unitario=Decimal("1"),
    )
    inscripcion.detalles = [detalle]
    assert inscripcion.buscar_detalle_por_curso(42) is detalle
    assert inscripcion.buscar_detalle_por_curso(99) is None


def test_detalle_inscripcion_subtotal():
    detalle = DetalleInscripcion(
        id=1,
        inscripcion_id=1,
        curso_id=1,
        cantidad=3,
        arancel_unitario=Decimal("4.00"),
    )
    assert detalle.subtotal == Decimal("12.00")