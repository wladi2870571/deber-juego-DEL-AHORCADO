# ---------------------------------------------
# CAPA DE LOGICA
# Aqui estan las reglas del juego
# ---------------------------------------------

import random
import datos


# elige una palabra al azar de la lista
def elegir_palabra():
    palabras = datos.cargar_palabras()
    palabra = random.choice(palabras)
    return palabra


# devuelve la palabra con guiones
# ejemplo: palabra = GATO, usadas = [A]  ->  "_ A _ _"
def palabra_oculta(palabra, usadas):
    resultado = ""
    for letra in palabra:
        if letra in usadas:
            resultado = resultado + letra + " "
        else:
            resultado = resultado + "_ "
    return resultado


# FALTA (Paso 2): revisar la letra, ver si gano o perdio
