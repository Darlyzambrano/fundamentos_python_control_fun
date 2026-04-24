"""
Ejercicio 5 – Operadores lógicos and, or, not en condiciones.
Ejecutar: python src/condicionales/ej05_operadores_logicos.py
"""

edad = 17
permiso_parental = True

# Paréntesis dejan explícito el orden de evaluación
if (edad >= 18) or (edad >= 16 and permiso_parental):
    print("Puedes obtener la licencia de conducir.")
else:
    print("No cumples los requisitos para la licencia.")

dia = "sábado"
if dia == "sábado" or dia == "domingo":
    print("Es fin de semana.")
