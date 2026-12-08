entradas = ("12", "doce", "0", "101", "25", "8" , "3.5", "1", "100")

total_piezas = 0
entradas_aceptadas = 0

for texto in entradas:
    try:
        numero = int(texto)

    except ValueError:
        print("rechazada por formato")

    else:
        if 1<= numero <= 100:
            print("aceptada")
            total_piezas +=numero
        else:
            print("rechazada por cantidad fuera de rango")
    finally:
        print("fin del intento")
print("total de piiezas:", total_piezas)
print("entradas aceptadas:", entradas_aceptadas)