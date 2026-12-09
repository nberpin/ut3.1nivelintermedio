# 🐍 Python: ejercicios de `match` y bucles `while`

En este proyecto encontrarás 6 ejercicios basados en las preguntas del examen original de Moodle/CodeRunner. Se han organizado para trabajar desde Visual Studio Code y comprobar las soluciones con **pytest**.

## Preparación

Necesitas Python, [uv](https://docs.astral.sh/uv/) y Visual Studio Code. El profesor facilitará `pyproject.toml` en la carpeta principal; no tienes que crearlo ni modificarlo.

Abre en Visual Studio Code la carpeta principal del proyecto (donde está `pyproject.toml`) y abre una terminal integrada.

Comprueba las versiones:

```bash
python --version
uv --version
```

## Instalar dependencias

Desde la carpeta principal ejecuta:

```bash
uv sync
```

## Estructura

```text
examen-match-while/
├── pyproject.toml
├── uv.lock
├── README.md
├── Reto-01/
│   ├── reto_01.py
│   └── test_reto_01.py
├── Reto-02/
│   ├── reto_02.py
│   └── test_reto_02.py
├── Reto-03/
│   ├── reto_03.py
│   └── test_reto_03.py
├── Reto-04/
│   ├── reto_04.py
│   └── test_reto_04.py
├── Reto-05/
│   ├── reto_05.py
│   └── test_reto_05.py
└── Reto-06/
    ├── reto_06.py
    └── test_reto_06.py
```

Cada carpeta contiene:
- `reto_XX.py`: enunciado explicado, ejemplos de llamadas y resultados esperados en comentarios, y función sin completar.
- `test_reto_XX.py`: pruebas automáticas. No modifiques este archivo.

## Resolver los ejercicios

1. Lee el enunciado y los ejemplos en `reto_XX.py`.
2. Sustituye `pass` por tu código.
3. Respeta el nombre de la función y sus parámetros.
4. Si el enunciado exige `while` o `match/case`, debes utilizar esa estructura.
5. Guarda los cambios antes de ejecutar las pruebas.

## Ejecutar los tests

Para probar un ejercicio concreto:

```bash
uv run pytest Reto-01 -v
```

Cambia `Reto-01` por la carpeta que quieras comprobar.

Para ejecutar todos los tests:

```bash
uv run pytest -v
```

## Interpretar los resultados

- **PASSED**: la prueba se ha superado.
- **FAILED**: el resultado no coincide con el esperado. Revisa tu función.
- **ERROR**: hay un problema al importar o ejecutar el código, por ejemplo un error de sintaxis o un nombre incorrecto.

## Índice de ejercicios

| Nº | Ejercicio | Contenidos |
|---:|---|---|
| 1 | Interpretar operaciones con `match` | `match/case`, operaciones y condicionales |
| 2 | PIN con un máximo de tres intentos | `while`, índices, listas y límite de intentos |
| 3 | PIN recorriendo todos los intentos | `while`, índices y búsqueda |
| 4 | Buscar un número en una lista | `while`, índices y comparación |
| 5 | Clasificar una nota con `match` | `match/case` y agrupación de valores |
| 6 | Contar números positivos | `while`, índices, condiciones y contador |

## Normas de trabajo

- No cambies nombres de funciones ni parámetros.
- No modifiques los archivos `test_reto_XX.py`.
- No alteres las pruebas para hacer que tu solución aparezca como correcta.
- Los tests incluidos son públicos; el profesor podrá utilizar pruebas privadas adicionales para la evaluación.

¡Ánimo y buen trabajo!
