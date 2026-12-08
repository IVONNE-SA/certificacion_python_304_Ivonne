def calcular_promedio(*calificaciones):
    return sum(calificaciones)/ len (calificaciones)
calificacion1 = float(input("calificacion 1: "))
calificacion2 = float(input("calificacion 2: "))
calificacion3 = float(input("calificacion 3: "))
calificacion4 = float(input("calificacion 4: "))
print("el promedio final es:", calcular_promedio(calificacion1,calificacion2,calificacion3,calificacion4))