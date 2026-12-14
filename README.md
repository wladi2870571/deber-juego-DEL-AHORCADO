# Juego del Ahorcado educativo

**Proyecto integrador:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas

| Dato | Detalle |
|---|---|
| Integrantes | Wladimir Oña |
| Asignatura | Fundamentos de Programación (UIDE) |
| Docente | [Nombre del docente] |
| Semestre | Primer semestre |
| Fecha | Diciembre de 2026 (semana 8) |

## Objetivo del sistema

Ofrecer un juego sencillo para **practicar vocabulario y ortografía de forma entretenida**, con respuesta inmediata y sin depender de otra persona. Es un ejemplo de cómo la tecnología cambia la forma de aprender: el repaso se convierte en un juego.

## Descripción de funcionalidades

| N.º | Funcionalidad | Dónde está en el código |
|---|---|---|
| 1 | Menú con Jugar, Instrucciones y Salir | `ahorcado.py`, `presentacion.mostrar_menu()` |
| 2 | Elegir una palabra al azar desde `palabras.txt` | `datos.cargar_palabras()`, `logica.elegir_palabra()` |
| 3 | Mostrar la palabra con guiones: `_ _ _ _` | `logica.palabra_oculta()` |
| 4 | Validar la letra (vacía, varias letras, números o repetida) | `logica.revisar_letra()` |
| 5 | Mostrar la letra si está o restar un intento si no está | `presentacion.jugar()` |
| 6 | Dibujar el ahorcado según los errores (6 intentos) | `datos.dibujos`, `presentacion.mostrar_tablero()` |
| 7 | Avisar si ganó o perdió y preguntar si quiere jugar otra vez | `logica.gano()`, `logica.perdio()`, `ahorcado.py` |

La lista de palabras incluye animales, frutas, países, programación y **tecnología** (Internet, robot, nube, algoritmo…). Se pueden agregar más palabras en `palabras.txt` sin tocar el código.

## Video demostrativo

[Ver el video del juego funcionando](video/demo_ahorcado.mp4) (55 segundos): menú, instrucciones, validación de letras, una partida ganada y una perdida.

## ¿Cómo se juega?

1. El programa elige una palabra secreta al azar y la muestra con guiones.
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
├── diagramas/         -> diagramas de flujo, casos de uso y arquitectura
└── video/             -> video demostrativo del juego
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

## Relación con las 4 unidades

| Unidad | Semanas | Qué se aplicó |
|---|---|---|
| Unidad 1 | 1 y 2 | Selección del programa, diagramas funcionales y arquitectura |
| Unidad 2 | 3 y 4 | GitHub, diagramas de flujo, entorno de desarrollo, avance inicial |
| Unidad 3 | 5 y 6 | Condicionales, bucles y comentarios: juego completo |
| Unidad 4 | 7 y 8 | Funciones con una sola tarea, revisión de código y entrega final |

## Impacto de la tecnología y proyección

La tecnología permite aprender jugando, practicar a cualquier hora y compartir el código con otros. También trae retos, como la brecha digital y el exceso de tiempo frente a la pantalla. Mejoras futuras: interfaz gráfica o versión web, niveles y puntaje, categorías elegidas por el jugador, modo para dos jugadores y opciones de accesibilidad.

## Avance del proyecto

- **Paso 1:** repositorio, diagramas, entorno de desarrollo y primer avance (menú, instrucciones, elegir palabra y mostrarla con guiones).
- **Paso 2:** juego completo: pedir letras, validar, restar intentos, dibujar el ahorcado, ganar o perder y jugar otra vez.
- **Entrega final (semana 8):** README completo, palabras de tecnología, video demostrativo y documentación del proyecto.
