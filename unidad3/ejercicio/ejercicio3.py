#Definir texto de base con {}
plantilla="{}|subtotal|{:.2f}"
cliente="Luiz"
subtotal=300.60
expresion=plantilla.format(cliente,subtotal)
print(expresion)