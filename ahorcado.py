# ==============================================
#          JUEGO DEL AHORCADO EN PYTHON
# ==============================================
# Para jugar, escribe en la terminal:
#     python ahorcado.py

import random   # sirve para elegir una palabra al azar


# ----------------------------------------------
# PALABRAS DEL JUEGO (sin tildes)
# ----------------------------------------------
animales = ["perro", "gato", "elefante", "jirafa", "tortuga", "condor", "delfin"]
frutas = ["manzana", "platano", "naranja", "maracuya", "sandia", "papaya", "mandarina"]
paises = ["ecuador", "colombia", "peru", "argentina", "mexico", "chile", "bolivia"]


# ----------------------------------------------
# DIBUJOS DEL AHORCADO
# La posicion en la lista es el numero de errores
# dibujos[0] = 0 errores ... dibujos[6] = 6 errores
# ----------------------------------------------
dibujos = [
"""
  +---+
  |   |
      |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
      |
      |
=========""",
"""
  +---+
  |   |
  O   |
  |   |
      |
=========""",
"""
  +---+
  |   |
  O   |
 /|   |
      |
=========""",
"""
  +---+
  |   |
  O   |
 /|\\  |
      |
=========""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 /    |
=========""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
========="""
]

MAXIMO_ERRORES = 6


# ----------------------------------------------
# F1 - MENU PRINCIPAL
# ----------------------------------------------
def mostrar_menu():
    print()
    print("=====XD JUEGO DEL AHORCADO 67 XD =====")
    print("1. Jugar")
    print("2. Ver instrucciones")
    print("3. Salir")


def mostrar_instrucciones():
    print()
    print("INSTRUCCIONES:")
    print("- El juego elige una palabra secreta.")
    print("- Escribe una letra en cada turno.")
    print("- Si la letra esta en la palabra, se descubre.")
    print("- Si no esta, se dibuja una parte del ahorcado.")
    print("- Ganas si descubres la palabra antes de 6 errores.")


# ----------------------------------------------
# F2 - ELEGIR UNA PALABRA AL AZAR
# ----------------------------------------------
def elegir_palabra():
    while True:
        print()
        print("Elige una categoria:")
        print("1. Animales")
        print("2. Frutas")
        print("3. Paises")
        opcion = input("Opcion: ")

        if opcion == "1":
            return random.choice(animales), "Animales"
        elif opcion == "2":
            return random.choice(frutas), "Frutas"
        elif opcion == "3":
            return random.choice(paises), "Paises"
        else:
            print("Opcion no valida, intenta otra vez.")


# ----------------------------------------------
# F3 - PEDIR Y VALIDAR UNA LETRA
# ----------------------------------------------
def pedir_letra(letras_usadas):
    while True:
        letra = input("Escribe una letra: ")
        letra = letra.lower().strip()   # minusculas y sin espacios

        if letra == "":
            print("No escribiste nada.")
        elif len(letra) > 1:
            print("Escribe solo UNA letra.")
        elif not letra.isalpha():
            print("Solo se permiten letras.")
        elif letra in letras_usadas:
            print("Ya usaste esa letra, prueba otra.")
        else:
            return letra   # la letra es valida


# ----------------------------------------------
# F5 - MOSTRAR EL DIBUJO Y LA PALABRA
# ----------------------------------------------
def mostrar_tablero(palabra, categoria, letras_usadas, letras_falladas, errores):
    print(dibujos[errores])
    print("Categoria:", categoria)

    # Armar la palabra con guiones: p _ r r _
    progreso = ""
    for letra in palabra:
        if letra in letras_usadas:
            progreso = progreso + letra + " "
        else:
            progreso = progreso + "_ "
    print("Palabra:", progreso)

    print("Letras falladas:", letras_falladas)
    print("Intentos que te quedan:", MAXIMO_ERRORES - errores)


# ----------------------------------------------
# F6 - REVISAR SI YA SE ADIVINO LA PALABRA
# ----------------------------------------------
def palabra_completa(palabra, letras_usadas):
    for letra in palabra:
        if letra not in letras_usadas:
            return False   # falta al menos una letra
    return True            # estan todas las letras


# ----------------------------------------------
# UNA PARTIDA COMPLETA
# ----------------------------------------------
def jugar():
    palabra, categoria = elegir_palabra()   # F2
    letras_usadas = []
    letras_falladas = []
    errores = 0

    while True:
        mostrar_tablero(palabra, categoria, letras_usadas, letras_falladas, errores)   # F5

        letra = pedir_letra(letras_usadas)   # F3
        letras_usadas.append(letra)

        # F4 - verificar si la letra esta en la palabra
        if letra in palabra:
            print("¡Bien! La letra", letra, "esta en la palabra.")
        else:
            print("La letra", letra, "NO esta en la palabra.")
            letras_falladas.append(letra)
            errores = errores + 1

        # F6 - revisar si termino la partida
        if palabra_completa(palabra, letras_usadas):
            mostrar_tablero(palabra, categoria, letras_usadas, letras_falladas, errores)
            print("¡GANASTE! La palabra era:", palabra.upper())
            break
        if errores == MAXIMO_ERRORES:
            mostrar_tablero(palabra, categoria, letras_usadas, letras_falladas, errores)
            print("PERDISTE. La palabra era:", palabra.upper())
            break

    # PENDIENTE (F7): guardar el puntaje de cada partida


# ----------------------------------------------
# PROGRAMA PRINCIPAL (F1)
# ----------------------------------------------
while True:
    mostrar_menu()
    opcion = input("Elige una opcion: ")

    if opcion == "1":
        jugar()
    elif opcion == "2":
        mostrar_instrucciones()
    elif opcion == "3":
        print("¡Gracias por jugar! Adios.")
        break
    else:
        print("Opcion no valida.")
