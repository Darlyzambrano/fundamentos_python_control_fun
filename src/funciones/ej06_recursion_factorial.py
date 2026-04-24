"""
Ejercicio 6 – Recursión: factorial de n (n >= 0).
Ejecutar: python src/funciones/ej06_recursion_factorial.py
"""


def factorial(n: int) -> int:
    """Factorial: n! = n * (n-1)! ; 0! = 1."""
    if n < 0:
        raise ValueError("n debe ser mayor o igual que 0")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


print(f"5! = {factorial(5)}")
