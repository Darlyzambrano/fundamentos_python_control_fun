# Fundamentos de Python: estructuras de control y funciones

Proyecto académico (**GA1 220501093-04 AA1 EV02**) que integra ejercicios sobre **condicionales**, **estructuras iterativas** y **funciones** en Python 3.

## Requisitos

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

## Cómo ejecutar los ejercicios

Abre una terminal en la **raíz del proyecto** (`fundamentos_python_control_fun`) y ejecuta cada archivo con:

```bash
python ruta/al/archivo.py
```

En **Windows (PowerShell)**, desde la carpeta del proyecto:

```powershell
python src\condicionales\ej01_if_basico.py
```

En **Linux / macOS**:

```bash
python3 src/condicionales/ej01_if_basico.py
```

Cada script incluye en la parte superior un docstring con el comando exacto recomendado.

### Condicionales (`src/condicionales`)

| Archivo | Contenido |
|--------|-----------|
| `ej01_if_basico.py` | `if` simple y comparación |
| `ej02_if_else_par_impar.py` | `if` / `else` y operador `%` |
| `ej03_if_elif_else_nota.py` | `if` / `elif` / `else` y rangos |
| `ej04_match_case_fruta.py` | `match` / `case` (Python 3.10+) |
| `ej05_operadores_logicos.py` | `and`, `or`, `not` |
| `ej06_anidados_acceso.py` | condicionales anidados |
| `ej07_expresion_ternaria.py` | expresión condicional `x if c else y` |
| `ej08_cortocircuito.py` | cortocircuito con `and` y seguridad |

### Estructuras iterativas (`src/iterativas`)

| Archivo | Contenido |
|--------|-----------|
| `ej01_for_rango.py` | `for` con `range` |
| `ej02_while_contador.py` | `while` y contador |
| `ej03_for_cadena.py` | `for` sobre cadena |
| `ej04_break_continue.py` | `break` y `continue` |
| `ej05_tabla_multiplicar.py` | bucles anidados |
| `ej06_acumulador_suma.py` | acumulador en bucle |
| `ej07_comprension_lista.py` | list comprehension |
| `ej08_while_validacion.py` | `while` con condición compuesta |

### Funciones (`src/funciones`)

| Archivo | Contenido |
|--------|-----------|
| `ej01_saludo.py` | definición básica y docstring |
| `ej02_area_rectangulo.py` | `return` y parámetros |
| `ej03_parametros_default.py` | valores por defecto |
| `ej04_args_kwargs.py` | `*args` y `**kwargs` |
| `ej05_lambda_map.py` | `lambda` y `map` |
| `ej06_recursion_factorial.py` | recursión |
| `ej07_funcion_como_ciudadano.py` | función como argumento |

## Probar todos los scripts (opcional)

Desde la raíz del proyecto en PowerShell:

```powershell
Get-ChildItem -Recurse -Filter *.py src | ForEach-Object { python $_.FullName }
```

## Versionado con Git y publicación

1. Inicializar el repositorio en esta carpeta (si aún no existe):

   ```bash
   git init
   git add .
   git commit -m "Proyecto: condicionales, iterativas y funciones"
   ```

2. Crear un repositorio vacío en **GitHub** o **GitLab**.

3. Añadir el remoto y subir:

   ```bash
   git remote add origin https://github.com/TU_USUARIO/fundamentos_python_control_fun.git
   git branch -M main
   git push -u origin main
   ```

Sustituye la URL por la de tu repositorio real.

## Autor

Actividad de evidencia de aprendizaje — fundamentos de Python (estructuras de control y funciones).
