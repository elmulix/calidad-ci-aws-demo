"""Pruebas del handler de Lambda: se invoca como lo haría AWS, con un evento."""
import json

from app.handler import lambda_handler


def _invocar(params):
    respuesta = lambda_handler({"queryStringParameters": params}, None)
    return respuesta["statusCode"], json.loads(respuesta["body"])


def test_health_check():
    status, cuerpo = _invocar(None)
    assert status == 200
    assert cuerpo["estado"] == "ok"


def test_calculo_correcto():
    status, cuerpo = _invocar({"precio": "100", "cupon": "BUENFIN"})
    assert status == 200
    assert cuerpo["total"] == 98.6
    assert cuerpo["moneda"] == "MXN"


def test_precio_invalido_devuelve_400():
    status, cuerpo = _invocar({"precio": "gratis"})
    assert status == 400
    assert "no válido" in cuerpo["error"]
