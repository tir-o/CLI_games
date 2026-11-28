import random
# Menu del juego
def menu():
    print("Par o impar")
    print("Juego sencillo CLI")
    print("Elige par (p) o impar (i)")
    print("Di un numero del 1 al 10; la maquina tambien elige uno del 1 al 10")
    print("Si la suma es de lo que elegiste, ganas")
    print("Escribe 'como se juega' para ver las reglas completas")

# Reglas completas del juego
def reglas():
    print("--- Como se juega ---")
    print("Tu eliges par (p) o impar (i) y escribes un numero del 1 al 10.")
    print("La maquina elige otro numero del 1 al 10 al azar.")
    print("Se suman los dos numeros: si el total es de lo que elegiste, ganas.")
    print("Un numero es par si se divide entre 2 sin resto (2, 4, 6, 8, 10).")
    print("Es impar si sobra 1 al dividirlo entre 2 (1, 3, 5, 7, 9).")
    print("Ejemplo: tu 4 + maquina 7 = 11, que es impar; gana quien eligio impar.")
    print("El marcador acumula victorias y derrotas de todas las partidas.")
    print("Al terminar escribe s para jugar otra vez o n para salir.")
    print("Escribe 'como se juega' en el menu para volver a ver esto.")
    print("---------------------")

# Marcador de partidas
ganadas = 0
perdidas = 0

# Bucle principal: permite jugar varias partidas
while True:
    menu()
    respuesta = input("Par o impar (p/i): ").strip().lower()
    respuesta = respuesta.replace("ó", "o")

    if respuesta == "como se juega" or respuesta == "reglas" or respuesta == "ayuda":
        reglas()
        print("")
        continue

    if respuesta == "p" or respuesta == "par":
        elegido = "par"
    elif respuesta == "i" or respuesta == "impar":
        elegido = "impar"
    else:
        print("Esa opcion no existe, prueba otra vez")
        print("")
        continue

    numero = int(input("Di un numero del 1 al 10: "))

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
