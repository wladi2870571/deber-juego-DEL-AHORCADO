# =============================================
#  JUEGO DEL AHORCADO
#  Proyecto de programacion - Primer semestre
#
#  El programa esta dividido en 3 capas:
#   - presentacion.py: menu y pantalla
#   - logica.py: reglas del juego
#   - datos.py: palabras y dibujos
#
#  Para jugar: python ahorcado.py
# =============================================

import presentacion

salir = False

# menu principal, se repite hasta que el jugador elija Salir
while salir == False:
    opcion = presentacion.mostrar_menu()

    if opcion == "1":
        otra_vez = "S"
        # se juega mientras el jugador quiera
        while otra_vez == "S":
            presentacion.jugar()
            otra_vez = input("¿Quieres jugar otra vez? (S/N): ").upper()
    elif opcion == "2":
        presentacion.mostrar_instrucciones()
    elif opcion == "3":
        salir = True
    else:
        print("Opcion no valida, escribe 1, 2 o 3.")

print("Gracias por jugar. ¡Adios!")
