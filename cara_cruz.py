# Juego: Cara o cruz (muy fácil, con el estilo simple de los otros juegos).
#
# El ordenador elige al azar entre "Cara" y "Cruz" con random.choice().
# El jugador escribe "cara" o "cruz" (o 1 para cara y 2 para cruz).
# Se muestra qué salió y si el jugador acertó o no.
# Lleva un marcador de aciertos y pregunta al final si quiere jugar otra vez (s/n).
# Solo usa la librería estándar random.
import random

# Menú del juego
def menu():
    print("Cara o cruz")
    print("Juego sencillo CLI")
    print("1. Cara")
    print("2. Cruz")
    print("3. Como se juega (reglas)")
    print("4. Salir")
    print("Tambien vale escribir cara o cruz")

# Reglas completas del juego
def reglas():
    print("--- Como se juega ---")
    print("El ordenador elige al azar entre cara y cruz.")
    print("Tu escribes 1 para cara o 2 para cruz, o directamente el nombre.")
    print("Si coincides con lo que salio, ganas; si no, pierdes.")
    print("El marcador acumula aciertos y fallos de todas las partidas.")
    print("Al terminar escribe s para jugar otra vez o n para salir.")
    print("Escribe 3 o 'como se juega' en el menu para volver a ver esto.")
    print("---------------------")

# Marcador de partidas
ganadas = 0
perdidas = 0

# Bucle principal: permite jugar varias partidas
while True:
    menu()
    respuesta = input("Que eliges: ").strip().lower()
    respuesta = respuesta.replace("á", "a").replace("ó", "o")

    if respuesta == "3" or respuesta == "como se juega" or respuesta == "reglas" or respuesta == "ayuda":
        reglas()
        print("")
        continue

    if respuesta == "4" or respuesta == "salir":
        print("Hasta luego")
        print("Marcador final:", ganadas, "ganadas y", perdidas, "perdidas")
        break

    if respuesta == "1" or respuesta == "cara":
        elegido = "cara"
    elif respuesta == "2" or respuesta == "cruz":
        elegido = "cruz"
    else:
        print("Esa opcion no existe, prueba otra vez")
        print("")
        continue

    salido = random.choice(["cara", "cruz"])
    print("Ha salido", salido)

    if salido == elegido:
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
    if otra.strip().lower() != "s":
        print("Hasta luego")
        print("Marcador final:", ganadas, "ganadas y", perdidas, "perdidas")
        break
    print("")
