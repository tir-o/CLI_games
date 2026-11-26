import random
# Menu del juego
def menu():
    print("Par o impar")
    print("Juego sencillo CLI")
    print("Elige par (p) o impar (i)")
    print("Di un numero del 1 al 10; la maquina tambien elige uno del 1 al 10")
    print("Si la suma es de lo que elegiste, ganas")
# Marcador de partidas
ganadas = 0
perdidas = 0

# Bucle principal: permite jugar varias partidas
while True:
    menu()
    respuesta = input("Par o impar (p/i): ").strip().lower()

    if respuesta == "p" or respuesta == "par":
        elegido = "par"
    elif respuesta == "i" or respuesta == "impar":
        elegido = "impar"
    else:
        print("Esa opcion no existe, prueba otra vez")
        print("")
        continue

    try:
        numero = int(input("Di un numero del 1 al 10: "))
    except ValueError:
        print("Escribe un numero entero")
        print("")
        continue

    if numero < 1 or numero > 10:
        print("El numero debe estar entre 1 y 10")
        print("")
        continue

    maquina = random.randint(1, 10)
    total = numero + maquina
    if total % 2 == 0:
        resultado = "par"
    else:
        resultado = "impar"

    print("La maquina elige", maquina)
    print("La suma es", total, "que es", resultado)

    if resultado == elegido:
        print("Has ganado")
        ganadas = ganadas + 1
    else:
        print("Has perdido")
        perdidas = perdidas + 1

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
