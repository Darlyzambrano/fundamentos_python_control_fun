"""
Ejercicio 7 – Funciones de orden superior: aplicar una función a cada elemento.
Ejecutar: python src/funciones/ej07_funcion_como_ciudadano.py
"""


def aplicar_a_lista(func, items: list) -> list:
    """Devuelve una nueva lista con func aplicado a cada elemento."""
    return [func(x) for x in items]


def cuadrado(x: int) -> int:
    return x * x


numeros = [1, 2, 3]
print(aplicar_a_lista(cuadrado, numeros))
