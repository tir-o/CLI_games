# Juego: Dados (muy fácil, con el estilo simple de los otros juegos).
#
# El ordenador tira un dado del 1 al 6 con random.randint(1, 6).
# El jugador intenta adivinar escribiendo un número del 1 al 6.
# Se muestra el resultado del dado y si el jugador acertó o no.
# Lleva un marcador de aciertos y pregunta al final si quiere jugar otra vez (s/n).
# Solo usa la librería estándar random.
import random

# Menú del juego
def menu():
    print("Dados")
    print("Juego sencillo CLI")
    print("1. Jugar")
    print("2. Como se juega (reglas)")
    print("3. Salir")
    print("5. Multijugador")

# Reglas completas del juego
def reglas():
    print("--- Como se juega ---")
    print("El ordenador tira un dado del 1 al 6 al azar.")
    print("Tu escribes un numero del 1 al 6 intentando adivinar lo que saldra.")
    print("Elige 1 para jugar y despues escribe tu numero entero del 1 al 6.")
    print("La opcion 5 (o 'multijugador') pregunta cuantos jugadores sois y")
    print("pide un numero a cada uno antes de revelar el dado.")
    print("Si tu numero coincide con el dado, ganas; si no, pierdes.")
    print("El marcador acumula aciertos y fallos de todas las partidas.")
    print("Al terminar escribe s para jugar otra vez o n para salir.")
    print("Tambien puedes escribir salir en el menu, o 2 para volver a ver esto.")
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

    jugadores = 1
    if respuesta == "5" or respuesta == "multijugador":
        jugadores = int(input("Cuantos jugadores sois: "))
        if jugadores < 1:
            print("Escribe un numero mayor que 0")
            print("")
            continue
    elif respuesta != "1" and respuesta != "jugar":
        print("Esa opcion no existe, prueba otra vez")
        print("")
        continue

    numeros = []
    jugador = 1
    while jugador <= jugadores:
        if jugadores == 1:
            numero = int(input("Adivina el dado (1-6): "))
        else:
            numero = int(input("Numero del jugador " + str(jugador) + " (1-6): "))
        if numero < 1 or numero > 6:
            print("El numero debe estar entre 1 y 6")
            print("")
            continue
        numeros.append(numero)
        jugador = jugador + 1

    dado = random.randint(1, 6)
    print("El dado saco", dado)

    jugador = 1
    while jugador <= jugadores:
        numero = numeros[jugador - 1]
        if numero == dado:
            if jugadores == 1:
                print("Has ganado")
            else:
                print("Jugador", jugador, "ha ganado")
            ganadas = ganadas + 1
        else:
            if jugadores == 1:
                print("Has perdido")
            else:
                print("Jugador", jugador, "ha perdido")
            perdidas = perdidas + 1
        jugador = jugador + 1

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
