#solicitamos el dato cliente
cliente= input("nombre",).strip()
#Solicitamos el dato cantidad
cantidad=int(input("cantidad:"))
#solicitamos el dato precio
precio=float(input("precio por unidad"))

subtotal=precio*cantidad
print(f"{cliente}|subtotal|{subtotal:.2f}")