import random
# Menu del juego
def menu():
    print("Piedra, papel o tijera")
    print("Juego sencillo CLI")
    print("Opciones:")
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")
    print("4. Partidas seguidas")
    print("5. Como se juega (reglas)")
    print("Tambien vale escribir piedra, papel o tijera")

# Reglas completas del juego
def reglas():
    print("--- Como se juega ---")
    print("Tu eliges piedra, papel o tijera y la maquina elige otra al azar.")
    print("Escribe 1, 2 o 3, o directamente el nombre de la jugada.")
    print("Piedra gana a tijera; tijera gana a papel; papel gana a piedra.")
    print("Si los dos eligen lo mismo, es empate y nadie suma punto.")
    print("La opcion 4 (o 'partidas') te pregunta cuantas partidas seguidas quieres:")
    print("escribe un numero entero mayor que 0 y elige en cada una de ellas.")
    print("El marcador acumula ganadas, perdidas y empates de todas las rondas.")
    print("Al final de cada ronda escribe s o si para seguir, o n para terminar.")
    print("Escribe 5 o 'como se juega' en el menu para volver a ver esto.")
    print("---------------------")

# Marcador de partidas
ganadas = 0
perdidas = 0
empates = 0

# Bucle principal: permite jugar varias rondas
while True:
    menu()
    respuesta = input("Que eliges: ").strip().lower()
    respuesta = respuesta.replace("á", "a").replace("ó", "o")

    if respuesta == "5" or respuesta == "como se juega" or respuesta == "reglas" or respuesta == "ayuda":
        reglas()
        print("")
        continue

    # Elegimos cuantas partidas se van a jugar en esta ronda
    if respuesta == "1" or respuesta == "piedra":
        partidas = 1
        primera_eleccion = 1
    elif respuesta == "2" or respuesta == "papel":
        partidas = 1
        primera_eleccion = 2
    elif respuesta == "3" or respuesta == "tijera":
        partidas = 1
        primera_eleccion = 3
    elif respuesta == "4" or respuesta == "partidas":
        partidas = int(input("Cuantas partidas quieres: "))
        if partidas < 1:
            print("Escribe un numero mayor que 0")
            print("")
            continue
        primera_eleccion = None
    else:
        print("Esa opcion no existe, prueba otra vez")
        print("")
        continue

    # Bucle de la ronda: una o varias partidas seguidas
    jugada = 0
    while jugada < partidas:
        if jugada == 0 and primera_eleccion is not None:
            jugador = primera_eleccion
        else:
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

        jugada = jugada + 1

        # Mostramos el marcador
        print("Marcador:", ganadas, "ganadas,", perdidas, "perdidas y", empates, "empates")
        print("")

    # Preguntamos si quiere otra ronda
    quiere = input("Quieres otra ronda? (s/n): ").strip().lower()
    if quiere != "s" and quiere != "si":
        print("Hasta luego")
        print("Marcador final:", ganadas, "ganadas,", perdidas, "perdidas y", empates, "empates")
        break
    print("")
