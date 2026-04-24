"""
Ejercicio 6 – Condicionales anidados: la contraseña solo se valida si el usuario es correcto.
Ejecutar: python src/condicionales/ej06_anidados_acceso.py
"""

usuario = "admin"
contrasena = "1234"

if usuario == "admin":
    if contrasena == "1234":
        print("Acceso concedido.")
    else:
        print("Contraseña incorrecta.")
else:
    print("Usuario no reconocido.")
