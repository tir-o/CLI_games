# Juego: Ruleta rusa de texto (muy fácil, con el estilo simple de los otros juegos; solo simulación, sin violencia real).
#
# El ordenador elige al azar una casilla perdedora del 1 al 6 con random.randint(1, 6).
# El jugador elige una casilla del 1 al 6.
# Se "gira el tambor" (¡clic!) y se dice si el jugador se salvó o perdió.
# Lleva un marcador de rondas ganadas y pregunta al final si quiere jugar otra vez (s/n).
# Solo usa la librería estándar random.
import random

# Menú del juego
def menu():
    print("Ruleta rusa")
    print("Juego sencillo CLI (solo simulacion)")
    print("1. Girar el tambor")
    print("2. Como se juega (reglas)")
    print("3. Salir")
    print("Tambien vale escribir girar")

# Reglas completas del juego
def reglas():
    print("--- Como se juega ---")
    print("Es una simulacion de texto, sin violencia real.")
    print("El ordenador elige al azar una casilla perdedora del 1 al 6.")
    print("Tu eliges una casilla del 1 al 6 antes de girar el tambor.")
    print("Al girar se escucha un clic y se compara tu casilla con la perdedora.")
    print("Si no coincide, te salvaste y sumas una ronda ganada; si coincide, pierdes.")
    print("El marcador acumula rondas ganadas y perdidas de todas las partidas.")
    print("Al terminar escribe s para jugar otra vez o n para salir.")
    print("Escribe 2 o 'como se juega' en el menu para volver a ver esto.")
    print("---------------------")

# Marcador de partidas
ganadas = 0
perdidas = 0

# Bucle principal: permite jugar varias partidas
while True:
    menu()
    respuesta = input("Que quieres hacer: ").strip().lower()
    respuesta = respuesta.replace("ó", "o")

    if respuesta == "2" or respuesta == "como se juega" or respuesta == "reglas" or respuesta == "ayuda":
        reglas()
        print("")
        continue

    if respuesta == "3" or respuesta == "salir":
        print("Hasta luego")
        print("Marcador final:", ganadas, "ganadas y", perdidas, "perdidas")
        break

    if respuesta != "1" and respuesta != "jugar" and respuesta != "girar":
        print("Esa opcion no existe, prueba otra vez")
        print("")
        continue

    casilla = int(input("Elige una casilla del 1 al 6: "))
    if casilla < 1 or casilla > 6:
        print("La casilla debe estar entre 1 y 6")
        print("")
        continue

    perdedora = random.randint(1, 6)
    print("Clic. Gira el tambor...")
    print("La casilla perdedora era", perdedora)

    if casilla != perdedora:
        print("Te has salvado")
        ganadas = ganadas + 1
    else:
        print("Has perdido")
        perdidas = perdidas + 1

    # Mostramos el marcador
    print("Marcador:", ganadas, "ganadas y", perdidas, "perdidas")

    # Preguntamos si quiere jugar otra vez
    print("")
    otra = input("Quieres jugar otra vez? (s/n): ")
    if otra.strip().lower() != "s":
        print("Hasta luego")
        print("Marcador final:", ganadas, "ganadas y", perdidas, "perdidas")
        break
    print("")
