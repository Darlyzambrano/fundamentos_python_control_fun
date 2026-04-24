"""
Ejercicio 7 – Expresión condicional (ternario): valor en una sola línea.
Ejecutar: python src/condicionales/ej07_expresion_ternaria.py
"""

edad = 17
mensaje = "Eres mayor de edad." if edad >= 18 else "Eres menor de edad."
print(mensaje)

a, b = 1, 2
print("El máximo es:", a if a > b else b)
