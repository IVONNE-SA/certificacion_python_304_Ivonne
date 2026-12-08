"""Demuestra como crear, verificar y eliminar un arhivo de prueba"""
import os
from tempfile import TemporaryDirectory
#crea una carpeta temporal que se limpia al salir del bloque with
with TemporaryDirectory() as carpeta:
    #construye la reut a de borrador.txt dentro de la carpeta temporal
    ruta=os.path.join(carpeta,"borrador.txt")
    #El modo x crea un archivo nuevo y evita sobreescribirlo
    with open (ruta,"x", encoding="utf-8") as archivo:
        archivo.write("Prueba de eliminacion")
    #exists() comprueba si la ruta existe e isfile() comprueba si el archivo existe
    print("Existe", os.path.exists(ruta))
    print("Es archivo", os.path.isfile(ruta))
    #El bloque with open() ya cerro el archio ahora se puede eliminar
    os.remove(ruta)
    print("Aun existe", os.path.exists(ruta))