# Fundamentos de Python: estructuras de control y funciones

GA1 220501093-04 AA1 EV02 – Fundamentos de Python: estructuras de control y funciones.


# Ficha: 3144585

- [Python 3.10 o superior](https://www.python.org/downloads/) (necesario para `match` / `case` en `ej04_match_case_fruta.py`).
- Terminal o línea de comandos.


## Estructura del proyecto

```text
fundamentos_python_control_fun/
├── README.md
├── .gitignore
└── src/
    ├── condicionales/
    ├── iterativas/
    └── funciones/
```


### Condicionales (`src/condicionales`)

En `ej01_if_basico.py` se usa un `if` simple: como `edad = 20` y se cumple `edad >= 18`, la condición es verdadera y por eso se imprime que es mayor de edad. En `ej02_if_else_par_impar.py`, el operador `%` calcula el residuo de dividir entre 2; como `15 % 2` da `1`, no entra al `if` de número par y cae en `else`, mostrando que es impar.

En `ej03_if_elif_else_nota.py`, con `nota = 87`, primero se evalúa si es `>= 90` (falso), luego si es `>= 80` (verdadero), por eso imprime "Notable" y ya no revisa más bloques. En `ej04_match_case_fruta.py`, el valor `"naranja"` coincide con `case "naranja"`, así que se ejecuta exactamente ese caso.

En `ej05_operadores_logicos.py`, la condición de licencia combina `or` y `and`: como tiene 17 años y permiso parental, la expresión compuesta resulta verdadera. Además, el valor `"sábado"` activa la condición de fin de semana por el `or`. En `ej06_anidados_acceso.py`, primero se valida el usuario y solo si pasa esa validación se revisa contraseña; como ambos datos son correctos, se concede el acceso.

En `ej07_expresion_ternaria.py`, el ternario toma una rama u otra según la condición: con `edad = 17` se selecciona el mensaje de menor de edad. Luego, al comparar `a = 1` y `b = 2`, devuelve `2` por ser el mayor. En `ej08_cortocircuito.py` se muestra cortocircuito con `and`: si la lista está vacía, Python no evalúa `lista[0]` y evita error; de igual forma, si `divisor != 0` es falso, no intenta la división.

### Estructuras iterativas (`src/iterativas`)

En `ej01_for_rango.py`, `range(1, 6)` produce los números del 1 al 5, porque el límite superior no se incluye; por eso se imprimen esos cinco valores. En `ej02_while_contador.py`, el contador inicia en 1 y aumenta de uno en uno mientras `contador <= limite`; cuando pasa a 6, la condición deja de cumplirse y el bucle termina.

En `ej03_for_cadena.py`, el `for` recorre una cadena carácter por carácter, por eso aparecen las letras de `"Python"` en líneas separadas. En `ej04_break_continue.py`, cuando `n` vale 5 se usa `continue` para saltar ese valor, y cuando `n` vale 8 se imprime y después `break` detiene totalmente el ciclo.

En `ej05_tabla_multiplicar.py`, el bucle externo maneja la fila y el interno la columna; por eso para cada fila se calculan varias multiplicaciones y se arma una tabla pequeña. En `ej06_acumulador_suma.py`, la variable `total` va acumulando del 1 al 100, y el resultado final es 5050.

En `ej07_comprension_lista.py`, la comprensión toma los pares entre 2 y 10 y calcula su cuadrado, generando `[4, 16, 36, 64, 100]`. En `ej08_while_validacion.py`, el ciclo continúa mientras haya intentos disponibles y no exista éxito; como el éxito está simulado en el intento 2, ahí se detiene.

### Funciones (`src/funciones`)

En `ej01_saludo.py`, la función `saludar` recibe un nombre y lo inserta en el mensaje con un `f-string`; al llamarla con `"Ana"`, ese es el texto que aparece. En `ej02_area_rectangulo.py`, la función retorna `base * altura`, así que con 5 y 3 el resultado mostrado es 15.

En `ej03_parametros_default.py`, cuando llamas `potencia(3)` no envías exponente y Python usa el valor por defecto `2`; en cambio, `potencia(2, 5)` sí usa el 5 que se pasa explícitamente. En `ej04_args_kwargs.py`, `*args` agrupa varios números en una tupla para sumarlos y `**kwargs` agrupa datos nombrados para imprimir una ficha con clave y valor.

En `ej05_lambda_map.py`, `map` aplica la función `lambda x: x * 2` a cada elemento de la lista original, por eso cada número sale duplicado. En `ej06_recursion_factorial.py`, `factorial(5)` se resuelve como `5 * factorial(4)` y así sucesivamente hasta llegar al caso base `n <= 1`, que devuelve 1 y permite cerrar todas las llamadas.

En `ej07_funcion_como_ciudadano.py`, una función se pasa como argumento de otra: `aplicar_a_lista` recibe `cuadrado` y la ejecuta sobre cada número, transformando `[1, 2, 3]` en `[1, 4, 9]`.


## Autor

Darly Johana Zambrano Zambrano

Actividad de evidencia de aprendizaje — fundamentos de Python (estructuras de control y funciones).
