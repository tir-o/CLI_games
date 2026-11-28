import random
# Menu del juego
def menu():
    print("Adivina el numero")
    print("Juego sencillo CLI")
    print("0. Como se juega (reglas)")
    print("Modos:")
    print("1. Facil (1,20)")
    print("2. Medio (1,40)")
    print("3. Dificil (1,60)")
    print("4. Master (1,80)")
    print("5. Pro (1,100)")
    print("6. Salir")
    print("Tambien vale escribir el nombre o el rango, por ejemplo: facil o 1,20")

# Reglas completas del juego
def reglas():
    print("--- Como se juega ---")
    print("El ordenador piensa un numero secreto y tu tienes que adivinarlo.")
    print("Elige un modo escribiendo 1-5, su nombre o un rango como 1,20.")
    print("Cuanto mas alto es el modo, mas grande es el rango y mas intentos tienes:")
    print("facil 1-20 (5 intentos), medio 1-40 (6), dificil 1-60 (7),")
    print("master 1-80 (8) y pro 1-100 (9).")
    print("En cada intento escribe un numero del rango. Si te pasas, te diremos")
    print("que el numero es mas pequeno; si te quedas corto, que es mas grande.")
    print("Ganas si aciertas antes de agotar los intentos; si no, se revela el numero.")
    print("El marcador suma una victoria o una derrota por cada partida.")
    print("Al terminar escribe s para jugar otra vez o n para salir.")
    print("Tambien puedes escribir salir en el menu, o 0 para volver a ver esto.")
    print("---------------------")

# Marcador de partidas
ganadas = 0
perdidas = 0

# Bucle principal: permite jugar varias partidas
while True:
    menu()
    # Leemos el modo como texto para aceptar "1", "facil" o "1,20"
    respuesta = input("Que modo quieres: ").strip().lower()
    respuesta = respuesta.replace("á", "a").replace("í", "i").replace("ó", "o")
    # Quitamos comas, puntos y guiones: "1,20" o "1-20" pasan a ser "120"
    compacta = respuesta.replace(",", "").replace(".", "").replace("-", "").replace(" ", "")

    if respuesta == "0" or respuesta == "como se juega" or respuesta == "reglas" or respuesta == "ayuda":
        reglas()
        print("")
        continue

    if respuesta == "6" or respuesta == "salir":
        modo = 6
    elif respuesta == "1" or respuesta == "facil" or compacta == "120":
        modo = 1
    elif respuesta == "2" or respuesta == "medio" or compacta == "140":
        modo = 2
    elif respuesta == "3" or respuesta == "dificil" or compacta == "160":
        modo = 3
    elif respuesta == "4" or respuesta == "master" or compacta == "180":
        modo = 4
    elif respuesta == "5" or respuesta == "pro" or compacta == "1100":
        modo = 5
    else:
        modo = -1

    # Elegimos el rango y los intentos segun el modo
    if modo == 1:
        limite = 20
        max_intentos = 5
    elif modo == 2:
        limite = 40
        max_intentos = 6
    elif modo == 3:
        limite = 60
        max_intentos = 7
    elif modo == 4:
        limite = 80
        max_intentos = 8
    elif modo == 5:
        limite = 100
        max_intentos = 9
    elif modo == 6:
        print("Hasta luego")
        print("Marcador final:", ganadas, "ganadas y", perdidas, "perdidas")
        break
    else:
        print("Ese modo no existe, prueba otra vez")
        print("")
        continue

    # Numero que hay que adivinar
    numero_secreto = random.randint(1, limite)
    intentos = 0
    ganado = False
    print("He pensado un numero del 1 al", limite)
    print("Tienes", max_intentos, "intentos")
    print("")

    # Bucle de la partida
    while intentos < max_intentos:
        intentos = intentos + 1
        numero = int(input("Di un numero: "))

        if numero == numero_secreto:
            print("Felicidades, has acertado en", intentos, "intentos")
            ganado = True
            break
        elif numero > numero_secreto:
            print("Has fallado. El numero es mas pequeno")
        else:
            print("Has fallado. El numero es mas grande")

        # Pista de cuantos intentos quedan
        quedan = max_intentos - intentos
        if quedan > 0:
            print("Te quedan", quedan, "intentos")
            print("")

    # Si se acaban los intentos sin acertar
    if ganado:
        ganadas = ganadas + 1
    else:
        perdidas = perdidas + 1
        print("Has perdido. El numero era", numero_secreto)

    # Mostramos el marcador
    print("Marcador:", ganadas, "ganadas y", perdidas, "perdidas")

    # Preguntamos si quiere jugar otra vez
    print("")
    otra = input("Quieres jugar otra vez? (s/n): ")
    if otra.lower() != "s":
        print("Hasta luego")
        print("Marcador final:", ganadas, "ganadas y", perdidas, "perdidas")
        break
    print("")
