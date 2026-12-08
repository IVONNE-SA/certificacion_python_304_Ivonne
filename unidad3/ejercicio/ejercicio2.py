#Guardar el texto "Teclado"
producto="teclado"
#declaramos la variable precio y le asignamos
precio=83.30
#Delaramos la variable total
total=precio*3
#Declaramos la variable descuento
descuento=0.15
des=total*descuento
#Mostramos el resultado en pantalla
print(f"{producto}:${total:.2f}")
#Mostramos el resultado en pantalla con f-string y . format
print("{}:${:.2f}".format(producto,total))
print("descuento:",format(descuento,".0%"))
print("{}:${:.2f}".format(producto,des))