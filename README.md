# Juego del Ahorcado

Proyecto de programación de primer semestre. Es el juego del ahorcado hecho en **Python** y se juega en la consola.

## ¿Cómo se juega?

1. El programa elige una palabra secreta al azar y la muestra con guiones: `_ _ _ _`
2. En cada turno escribes una letra.
3. Si la letra está en la palabra, aparece en su lugar.
4. Si no está, pierdes un intento y se dibuja una parte del muñeco.
5. Tienes 6 intentos. Ganas si descubres la palabra y pierdes si se completa el muñeco.

## Herramientas que usé

| Herramienta | Para qué |
|---|---|
| Python 3 | Lenguaje de programación |
| Visual Studio Code | Editor (IDE) para escribir el código |
| Git y GitHub Desktop | Guardar las versiones y subirlas a GitHub |
| GitHub | Repositorio del proyecto |

## Cómo ejecutarlo

1. Instalar Python 3 (https://www.python.org).
2. Descargar o clonar este repositorio.
3. Abrir la carpeta del proyecto en VS Code (o en una terminal dentro de la carpeta).
4. Ejecutar:

```
python ahorcado.py
```

## Archivos del proyecto

```
deber-juego-DEL-AHORCADO/
├── ahorcado.py        -> inicio del programa y menú principal
├── presentacion.py    -> capa de presentación (menú y pantalla)
├── logica.py          -> capa de lógica (reglas del juego)
├── datos.py           -> capa de datos (dibujos y lectura de palabras)
├── palabras.txt       -> lista de palabras secretas
└── diagramas/         -> diagramas de flujo, casos de uso y arquitectura
```

## Diagramas

Antes de programar hice estos diagramas. El código sigue lo que está en ellos.

### Diagrama de flujo
![Diagrama de flujo](diagramas/diagrama_flujo.png)

### Diagrama de casos de uso
![Casos de uso](diagramas/casos_de_uso.png)

### Arquitectura en 3 capas
![Arquitectura](diagramas/arquitectura_3_capas.png)

## Relación entre los diagramas y el código

| Parte del diagrama | Dónde está en el código |
|---|---|
| Elegir una palabra al azar | `logica.elegir_palabra()` |
| intentos = 6, mostrar la palabra con guiones | `presentacion.jugar()` y `logica.palabra_oculta()` |
| Pedir una letra | `input()` dentro de `presentacion.jugar()` |
| ¿Es una letra válida y nueva? | `logica.revisar_letra()` (if / elif / else) |
| ¿La letra está en la palabra? | `if letra in palabra:` en `presentacion.jugar()` |
| intentos = intentos − 1, dibujar una parte | `intentos = intentos - 1` y `datos.dibujos[errores]` |
| ¿Ya adivinó toda la palabra? | `logica.gano()` (bucle for) |
| ¿intentos = 0? | `logica.perdio()` |
| Conector A (volver a pedir letra) | el bucle `while` de `presentacion.jugar()` |
| ¿Jugar otra vez? / Conector B | el bucle `while otra_vez == "S"` en `ahorcado.py` |

## Avance del proyecto

- **Paso 1:** repositorio, diagramas, entorno de desarrollo y primer avance (menú, instrucciones, elegir palabra y mostrarla con guiones).
- **Paso 2:** juego completo: pedir letras, validar, restar intentos, dibujar el ahorcado, ganar o perder y jugar otra vez.
