"""
Ejercicio 1 – Función sin retorno explícito: saludo con un parámetro.
Ejecutar: python src/funciones/ej01_saludo.py
"""


def saludar(nombre: str) -> None:
    """Imprime un saludo personalizado."""
    print(f"Hola, {nombre}. Bienvenido/a.")


saludar("Ana")
