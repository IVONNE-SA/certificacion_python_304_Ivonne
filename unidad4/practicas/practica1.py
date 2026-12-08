def convertir_minutos(dato_ingresado):
    try:
        numero = int(dato_ingresado)
    except ValueError:
        print("El dato no es minuto")
    else:
        horas = numero // 60
        minutos_sobrantes = numero % 60
        print(f"Son{horas} horas y {minutos_sobrantes} minutos")
    finally:
        print("fin")

minutos_teclado = input("Numero entero: ")
convertir_minutos(minutos_teclado)