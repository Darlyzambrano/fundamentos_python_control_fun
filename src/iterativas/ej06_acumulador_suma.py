"""
Ejercicio 6 – Acumulador en bucle: suma de los números del 1 al 100.
Ejecutar: python src/iterativas/ej06_acumulador_suma.py
"""

total = 0
for n in range(1, 101):
    total += n

print(f"Suma del 1 al 100: {total}")
