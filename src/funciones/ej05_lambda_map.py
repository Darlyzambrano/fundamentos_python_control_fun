"""
Ejercicio 5 – Función lambda con map: duplicar cada elemento de una lista.
Ejecutar: python src/funciones/ej05_lambda_map.py
"""

valores = [1, 2, 3, 4]
dobles = list(map(lambda x: x * 2, valores))
print(dobles)
