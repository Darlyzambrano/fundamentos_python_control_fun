"""
Ejercicio 3 – Parámetros por defecto: potencia con exponente opcional.
Ejecutar: python src/funciones/ej03_parametros_default.py
"""


def potencia(base: float, exponente: int = 2) -> float:
    """Eleva base a exponente; si no se pasa exponente, usa 2."""
    return base**exponente


print(f"3^2 (por defecto): {potencia(3)}")
print(f"2^5: {potencia(2, 5)}")
