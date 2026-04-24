"""
Ejercicio 5 – Bucles anidados: tabla de multiplicar del 1 al 3 (filas x columnas).
Ejecutar: python src/iterativas/ej05_tabla_multiplicar.py
"""

for fila in range(1, 4):
    for columna in range(1, 4):
        print(f"{fila} x {columna} = {fila * columna}", end="  |  ")
    print()
