"""
Ejercicio 4 – match / case: clasificación por valor (Python 3.10+).
El case _ actúa como comodín (equivalente a un caso por defecto).
Ejecutar: python src/condicionales/ej04_match_case_fruta.py
"""

fruta = "naranja"

match fruta:
    case "manzana":
        print("La fruta es una manzana.")
    case "naranja":
        print("La fruta es una naranja.")
    case "plátano":
        print("La fruta es un plátano.")
    case _:
        print("Fruta desconocida.")
