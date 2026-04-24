"""
Ejercicio 4 – break y continue en un bucle for.
- break: sale del bucle.
- continue: salta al siguiente elemento sin ejecutar el resto del cuerpo.
Ejecutar: python src/iterativas/ej04_break_continue.py
"""

print("Números 1-10, saltando el 5 y deteniendo en el 8:")
for n in range(1, 11):
    if n == 5:
        continue
    if n == 8:
        print(n)
        break
    print(n)
