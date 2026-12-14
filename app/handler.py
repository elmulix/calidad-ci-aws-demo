"""Punto de entrada de AWS Lambda (invocada mediante una Function URL).

Ejemplo:  GET https://<id>.lambda-url.<region>.on.aws/?precio=100&cantidad=2&cupon=BUENFIN
"""
import json
import os

from app.precios import precio_final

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
    try:
        total = precio_final(
            params["precio"],
            int(params.get("cantidad", 1)),
            params.get("cupon"),
        )
    except ValueError as error:
        return _respuesta(400, {"error": str(error)})
    return _respuesta(200, {"total": total, "moneda": "MXN", "version": VERSION})
