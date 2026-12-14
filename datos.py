# ---------------------------------------------
# CAPA DE DATOS
# Aqui se guarda la informacion del juego:
# las palabras, los intentos y los dibujos
# ---------------------------------------------

# el jugador tiene 6 intentos (cabeza, cuerpo, 2 brazos y 2 piernas)
INTENTOS_MAXIMOS = 6

# letras que se pueden escribir
ALFABETO = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"

# dibujos del ahorcado, uno por cada error
# dibujos[0] = sin errores, dibujos[6] = muñeco completo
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
    =========""",
]


# esta funcion lee las palabras del archivo palabras.txt
# (hay una palabra en cada linea)
def cargar_palabras():
    lista = []
    archivo = open("palabras.txt", "r", encoding="utf-8")
    for linea in archivo:
        palabra = linea.strip().upper()
        # si la linea no esta vacia se agrega a la lista
        if palabra != "":
            lista.append(palabra)
    archivo.close()
    return lista
