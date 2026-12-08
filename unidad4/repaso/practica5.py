def convertir(texto):
    try:
        return int(texto)
    finally:
        print("Fin de la conversion")

print(convertir("8"))
try:
    convertir("ocho")
except ValueError:
    print("El código que llamó detectó el error")