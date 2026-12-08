with open("asistentes.txt", "r", encoding="utf-8") as archivo:
    #Lee solo la primera linea.
    primera = archivo.readline()
    print("Primera linea:", repr(primera))
    #Lee todo lo que da y lo devuelve en una cadena
    resto = archivo.read()
    print("Texto restante:", repr(resto))
    #El cursor ya esta al final del archivo.
    print("Lectura al final:",repr(archivo.readline()))
    #Regresa el cursor al inicio para leer otra vez.
    archivo.seek(0)
    #recorre las lineas una por una.
    for linea in archivo:
        print(linea.rstrip("\n"))


#Ivonne Santos Gómez
#ejemplo con x crear un archivo nuevo, si el archivo
#ya existe se genera un error
nombre= input("Escribe tu nombre:")
grupo = input("Escribe tu grupo.")
promedio = input("Escribe tu promedio")
#Abre los archivos y guardalos
archivo = open("datos.txt","a")
archivo.write(nombre + "," + grupo + "," + promedio + "\n")
archivo.close()

print("datos guardados")


#Practicas2_Mostrar datos
archivo = open("datos.txt","r")
contenido = archivo.read()
archivo.close()

print("datos guardados:")
print(contenido)