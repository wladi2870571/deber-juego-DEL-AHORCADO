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


# revisa si lo que escribio el jugador es una letra valida
# devuelve un mensaje de error, o "" si esta bien
def revisar_letra(letra, usadas):
    if len(letra) == 0:
        return "No escribiste nada."
    elif len(letra) > 1:
        return "Escribe solo UNA letra."
    elif letra not in datos.ALFABETO:
        return "Eso no es una letra (no uses numeros ni tildes)."
    elif letra in usadas:
        return "Ya usaste esa letra, prueba otra."
    else:
        return ""


# revisa si el jugador ya adivino toda la palabra
def gano(palabra, usadas):
    for letra in palabra:
        # si falta una letra todavia no gana
        if letra not in usadas:
            return False
    return True


# revisa si se acabaron los intentos
def perdio(intentos):
    if intentos == 0:
        return True
    else:
        return False
