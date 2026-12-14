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


# una partida completa (sigue el diagrama de flujo)
def jugar():
    palabra = logica.elegir_palabra()
    intentos = datos.INTENTOS_MAXIMOS
    usadas = []

    # se repite hasta que gane o pierda
    while logica.gano(palabra, usadas) == False and logica.perdio(intentos) == False:
        mostrar_tablero(palabra, usadas, intentos)
        letra = input("Escribe una letra: ").upper()

        error = logica.revisar_letra(letra, usadas)
        if error != "":
            # la letra no es valida, se vuelve a pedir
            print(">>", error)
        else:
            usadas.append(letra)
            if letra in palabra:
                print(">> Muy bien, la letra esta en la palabra.")
            else:
                intentos = intentos - 1
                print(">> La letra no esta. Pierdes un intento.")

    # cuando sale del while es porque gano o perdio
    mostrar_tablero(palabra, usadas, intentos)
    if logica.gano(palabra, usadas):
        print("¡GANASTE! La palabra era", palabra)
    else:
        print("PERDISTE. La palabra era", palabra)
