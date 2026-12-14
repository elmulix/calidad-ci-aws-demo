"""Reglas de precios de una tienda en línea (escenario: Buen Fin en México).

Funciones pequeñas y puras: fáciles de probar, de revisar y de medir.
"""

IVA = 0.16  # IVA general en México

# Cupones vigentes: código -> porcentaje de descuento
CUPONES = {
    "BUENFIN": 15,
    "BIENVENIDA": 10,
    "VIP": 20,
}

DESCUENTO_MAXIMO = 30  # ningún descuento combinado supera el 30 %


def validar_precio(precio):
    """Convierte el precio a float y comprueba que sea positivo."""
    try:
        valor = float(precio)
    except (TypeError, ValueError):
        raise ValueError(f"Precio no válido: {precio!r}")
    if valor <= 0:
        raise ValueError("El precio debe ser mayor que cero")
    return valor


def descuento_cupon(cupon):
    """Devuelve el porcentaje de descuento de un cupón (0 si no existe)."""
    if not cupon:
        return 0
    return CUPONES.get(cupon.strip().upper(), 0)


def descuento_volumen(cantidad):
    """Descuento por volumen: 5 % desde 10 piezas, 10 % desde 50."""
    if cantidad >= 50:
        return 10
    if cantidad >= 10:
        return 5
    return 0


def precio_final(precio, cantidad=1, cupon=None):
    """Precio total con descuentos (tope del 30 %) e IVA, redondeado a 2 decimales."""
    unitario = validar_precio(precio)
    if cantidad < 1:
        raise ValueError("La cantidad mínima es 1")
    descuento = min(descuento_cupon(cupon) + descuento_volumen(cantidad), DESCUENTO_MAXIMO)
    subtotal = unitario * cantidad * (1 - descuento / 100)
    return round(subtotal * (1 + IVA), 2)
