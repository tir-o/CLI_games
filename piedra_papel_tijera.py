import random
# Menu del juego
def menu():
    print("Piedra, papel o tijera")
    print("Juego sencillo CLI")
    print("Opciones:")
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")
    print("Tambien vale escribir piedra, papel o tijera")
# Marcador de partidas
ganadas = 0
perdidas = 0
empates = 0

# Bucle principal: permite jugar varias partidas
while True:
    menu()
    respuesta = input("Que eliges: ").strip().lower()
    respuesta = respuesta.replace("á", "a")

    if respuesta == "1" or respuesta == "piedra":
        jugador = 1
    elif respuesta == "2" or respuesta == "papel":
        jugador = 2
    elif respuesta == "3" or respuesta == "tijera":
        jugador = 3
    else:
        print("Esa opcion no existe, prueba otra vez")
        print("")
        continue

    nombres = {1: "piedra", 2: "papel", 3: "tijera"}
    maquina = random.randint(1, 3)
    print("La maquina elige", nombres[maquina])

    if jugador == maquina:
        print("Empate")
        empates = empates + 1
    elif (jugador == 1 and maquina == 3) or (jugador == 2 and maquina == 1) or (jugador == 3 and maquina == 2):
        print("Has ganado")
        ganadas = ganadas + 1
    else:
        print("Has perdido")
        perdidas = perdidas + 1

    # Mostramos el marcador
    print("Marcador:", ganadas, "ganadas,", perdidas, "perdidas y", empates, "empates")

    # Preguntamos si quiere jugar otra vez
    print("")
    otra = input("Quieres jugar otra vez? (s/n): ")
    if otra.lower() != "s":
        print("Hasta luego")
        print("Marcador final:", ganadas, "ganadas,", perdidas, "perdidas y", empates, "empates")
        break
    print("")
