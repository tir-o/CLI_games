import os
import subprocess
import sys

# Los juegos que hay en esta carpeta
juegos = [
    ("1", "Adivina el numero", "adivina_numero.py"),
    ("2", "Piedra, papel o tijera", "piedra_papel_tijera.py"),
    ("3", "Par o impar", "par_impar.py"),
    ("4", "Dados", "dados.py"),
    ("5", "Cara o cruz", "cara_cruz.py"),
    ("6", "Ruleta rusa", "ruleta_rusa.py"),
]

# Para que funcione también si se llama desde otra carpeta
carpeta = os.path.dirname(os.path.abspath(__file__))


def menu():
    print("Juegos CLI")
    print("Elige un juego:")
    for numero, nombre, archivo in juegos:
        print(numero + ". " + nombre)
    print("7. Salir")


def jugar(opcion):
    for numero, nombre, archivo in juegos:
        if opcion == numero:
            ruta = os.path.join(carpeta, archivo)
            subprocess.run([sys.executable, ruta])
            return
    print("Esa opcion no existe, prueba otra vez")


# Si se escribe "python3 juegos.py 2" se entra directo al juego 2
if len(sys.argv) > 1:
    if sys.argv[1] == "7" or sys.argv[1].lower() == "salir":
        print("Hasta luego")
    else:
        jugar(sys.argv[1])
else:
    while True:
        menu()
        respuesta = input("Que juego quieres: ").strip().lower()
        if respuesta == "7" or respuesta == "salir":
            print("Hasta luego")
            break
        jugar(respuesta)
        print("")
