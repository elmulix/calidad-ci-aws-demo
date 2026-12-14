"""Pruebas unitarias de las reglas de precios."""
import pytest

from app import precios


@pytest.mark.parametrize("entrada, esperado", [("100", 100.0), (49.9, 49.9), ("0.5", 0.5)])
def test_validar_precio_correcto(entrada, esperado):
    assert precios.validar_precio(entrada) == esperado


@pytest.mark.parametrize("entrada", ["abc", None, "", 0, -10])
def test_validar_precio_invalido(entrada):
    with pytest.raises(ValueError):
        precios.validar_precio(entrada)


@pytest.mark.parametrize("cupon, esperado", [
    ("BUENFIN", 15), (" buenfin ", 15), ("VIP", 20), ("NOEXISTE", 0), (None, 0), ("", 0),
])
def test_descuento_cupon(cupon, esperado):
    assert precios.descuento_cupon(cupon) == esperado


@pytest.mark.parametrize("cantidad, esperado", [(1, 0), (9, 0), (10, 5), (49, 5), (50, 10)])
def test_descuento_volumen(cantidad, esperado):
    # Valores límite: justo antes y justo en cada umbral
    assert precios.descuento_volumen(cantidad) == esperado


def test_precio_final_sin_descuentos():
    assert precios.precio_final(100) == 116.0          # solo IVA


def test_precio_final_con_cupon():
    assert precios.precio_final(100, 1, "BUENFIN") == 98.6   # 100 * 0.85 * 1.16


def test_precio_final_respeta_tope():
    # VIP (20) + volumen 50 piezas (10) = 30: justo en el tope
    assert precios.precio_final(10, 50, "VIP") == 406.0


def test_precio_final_cantidad_invalida():
    with pytest.raises(ValueError):
        precios.precio_final(100, 0)


def test_meses_sin_intereses_tres():
    # Solo se prueba el caso feliz: el resto del código nuevo queda sin cubrir
    assert precios.meses_sin_intereses(300, 3) == 116.0


def test_tabla_pagos_suma_el_total():
    pagos = precios.tabla_pagos(100, 3)
    assert len(pagos) == 3
    assert round(sum(p["monto"] for p in pagos), 2) == 116.0
