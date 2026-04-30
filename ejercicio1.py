archivo = "salida.txt"

while True:
    print("\n1. Ingresar paciente")
    print("2. Ver archivo")
    print("3. Salir")

    opcion = input("Digite una opción: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        apellido = input("Apellido: ")
        edad = input("Edad: ")

        f = open(archivo, "a")
        f.write(nombre + "|" + apellido + "|" + edad + "\n")
        f.close()

        print("Paciente guardado")

    elif opcion == "2":
        f = open(archivo, "r")
        print(f.read())
        f.close()

    elif opcion == "3":
        print("Fin del programa")
        break

    else:
        print("Opción incorrecta")
