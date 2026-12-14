# ---------------------------------------------
# CAPA DE PRESENTACION
# Es lo que ve el jugador: el menu y la pantalla del juego
# ---------------------------------------------

import datos
import logica


def mostrar_menu():
    print()
    print("==============================")
    print("      JUEGO DEL AHORCADO")
    print("==============================")
    print("1. Jugar")
    print("2. Instrucciones")
    print("3. Salir")
    opcion = input("Elige una opcion: ")
    return opcion


def mostrar_instrucciones():
    print()
    print("------ INSTRUCCIONES ------")
    print("- El programa elige una palabra secreta.")
    print("- La palabra se muestra con guiones: _ _ _ _")
    print("- En cada turno escribes una letra.")
    print("- Si la letra esta, aparece en su lugar.")
    print("- Si no esta, pierdes un intento y se dibuja el muñeco.")
    print("- Tienes 6 intentos.")
    print("- Ganas si descubres la palabra, pierdes si se completa el muñeco.")
    input("Presiona ENTER para volver al menu...")


# muestra el dibujo, la palabra con guiones y los intentos
def mostrar_tablero(palabra, usadas, intentos):
    errores = datos.INTENTOS_MAXIMOS - intentos
    print(datos.dibujos[errores])
    print()
    print("Palabra:", logica.palabra_oculta(palabra, usadas))
    print("Intentos:", intentos)
    print("Letras usadas:", usadas)


# AVANCE: por ahora solo elige la palabra y la muestra con guiones
# FALTA (Paso 2): pedir letras, restar intentos, ganar o perder
def jugar():
    palabra = logica.elegir_palabra()
    intentos = datos.INTENTOS_MAXIMOS
    usadas = []
    mostrar_tablero(palabra, usadas, intentos)
    print("(en construccion...)")
