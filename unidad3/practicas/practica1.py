#Ivonne Santos Gómez
#ejemplo con x crear un archivo nuevo, si el archivo
#ya existe se genera un error
def crear_archivo():
    try:
        nombre= input("Escribe tu nombre:")
        grupo = input("Escribe tu grupo.")
        promedio = input("Escribe tu promedio")
        #Abre los archivos y guardalos
        archivo = open("datos.txt","a")
        archivo.write(nombre + "," + grupo + "," + promedio + "\n")
        archivo.close()
    


print("datos guardados")
def leer_archivo():
    archivo = open("datos.txt","r")
    contenido = archivo.read()
    archivo.close()

    print("datos guardados:")
    print(contenido)
print("1.crear archivo")
print("2.Leer archivo")
opcion=int(input("introduce tu opcion (1/2)"))
if opcion==1:
    crear_archivo()
else:
    leer_archivo()