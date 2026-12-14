"""Punto de entrada de AWS Lambda (invocada mediante una Function URL).

Ejemplo:  GET https://<id>.lambda-url.<region>.on.aws/?precio=100&cantidad=2&cupon=BUENFIN
"""
import json
import os

from app.precios import precio_final, tabla_pagos

VERSION = os.environ.get("APP_VERSION", "local")  # el pipeline inyecta el SHA del commit


def _respuesta(status, cuerpo):
    return {
        "statusCode": status,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(cuerpo, ensure_ascii=False),
    }


def lambda_handler(event, context):
    params = (event or {}).get("queryStringParameters") or {}
    if "precio" not in params:
        # Sin parámetros: sirve como health check para el smoke test
        return _respuesta(200, {"estado": "ok", "version": VERSION})
    if "meses" in params:
        return _plan_pagos(params)
    try:
        total = precio_final(
            params["precio"],
            int(params.get("cantidad", 1)),
            params.get("cupon"),
        )
    except ValueError as error:
        return _respuesta(400, {"error": str(error)})
    return _respuesta(200, {"total": total, "moneda": "MXN", "version": VERSION})


def _plan_pagos(params):
    """GET ?precio=3000&meses=12 -> calendario de pagos a meses sin intereses."""
    try:
        pagos = tabla_pagos(
            params["precio"],
            int(params["meses"]),
            int(params.get("cantidad", 1)),
            params.get("cupon"),
        )
    except ValueError as error:
        return _respuesta(400, {"error": str(error)})
    return _respuesta(200, {"pagos": pagos, "moneda": "MXN", "version": VERSION})
