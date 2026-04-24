"""
Ejercicio 3 – if / elif / else: calificación por rangos de nota.
Solo se ejecuta el primer bloque cuya condición sea verdadera.
Ejecutar: python src/condicionales/ej03_if_elif_else_nota.py
"""

nota = 87

if nota >= 90:
    print("Calificación: Sobresaliente")
elif nota >= 80:
    print("Calificación: Notable")
elif nota >= 70:
    print("Calificación: Aprobado")
else:
    print("Calificación: Suspenso")
