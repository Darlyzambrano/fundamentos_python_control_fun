"""
Ejercicio 8 – Evaluación de cortocircuito con and: evita IndexError en listas vacías.
Si la primera condición es falsa, la segunda no se evalúa.
Ejecutar: python src/condicionales/ej08_cortocircuito.py
"""

lista = []

if lista and lista[0] == "Python":
    print("El primer elemento es 'Python'.")
else:
    print("Lista vacía o el primer elemento no es 'Python'.")

dividendo, divisor = 10, 0
if divisor != 0 and dividendo / divisor > 1:
    print("El resultado de la división es mayor que 1.")
else:
    print("No es posible dividir entre cero o el cociente no es mayor que 1.")
