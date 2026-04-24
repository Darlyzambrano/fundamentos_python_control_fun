"""
Ejercicio 4 – *args y **kwargs: argumentos posicionales y por nombre variables.
Ejecutar: python src/funciones/ej04_args_kwargs.py
"""


def sumar_todos(*numeros: float) -> float:
    """Suma todos los números posicionales recibidos."""
    total = 0.0
    for n in numeros:
        total += n
    return total


def mostrar_ficha(**datos: str) -> None:
    """Imprime pares clave=valor pasados como argumentos nombrados."""
    for clave, valor in datos.items():
        print(f"{clave}: {valor}")


print(f"Suma: {sumar_todos(1, 2, 3, 4)}")
print("Ficha:")
mostrar_ficha(nombre="Ana", ciudad="Bogotá", rol="estudiante")
