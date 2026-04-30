import os

# carpeta donde están los archivos
carpeta = "patients"

# crear carpeta de salida
if not os.path.exists("his"):
    os.mkdir("his")

salida = open("his/hce.txt", "w")
salida.write("Id|Nombre|Apellido|Edad|Género|FechaNacimiento|EPS\n")

# leer archivos de patients
for archivo in os.listdir(carpeta):
    if archivo.endswith(".txt"):
        f = open(carpeta + "/" + archivo, "r")
        lineas = f.readlines()
        f.close()

        id = lineas[0].strip()
        nombre = lineas[1].strip()
        apellido = lineas[2].strip()
        edad = lineas[3].strip()
        genero = lineas[4].strip()
        fecha = lineas[5].strip()
        eps = lineas[6].strip()

        salida.write(id + "|" + nombre + "|" + apellido + "|" + edad + "|" + genero + "|" + fecha + "|" + eps + "\n")

salida.close()

print("Proceso terminado")