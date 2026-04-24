"""
Ejercicio 8 – while con condición de salida: simula reintentos hasta un máximo.
Ejecutar: python src/iterativas/ej08_while_validacion.py
"""

intentos = 0
max_intentos = 3
exito = False

while intentos < max_intentos and not exito:
    intentos += 1
    # Simulación: éxito en el segundo intento
    if intentos == 2:
        exito = True
        print(f"Operación correcta en el intento {intentos}.")
    else:
        print(f"Intento {intentos}: reintentando...")
