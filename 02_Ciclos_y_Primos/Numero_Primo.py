def detector_primos():
    print("\n--- Detector de Números Primos ---")
    print("seleccione una opcion")
    print("[1] Saber si mi numero es primo")
    print("[2] darme numeros primos desde 2 al 100")

    Elec = int(input("Escriba una opcion: "))

    if Elec == 1:
        print("Detector de numeros primos")
        Valor = int(input("Escriba su numero: "))
        lista_Primo = []
        if Valor > 1:
            for x in range(2, Valor):
                residuo = Valor % x
                if residuo == 0:
                    lista_Primo.append(x)
        if len(lista_Primo) == 0:
            print(f"El numero {Valor} es primo")
        else:
            print("Su numero no es primo")

    elif Elec == 2:
        print("Numeros desde el 2 al 100")
        lista_Primos = []

        for y in range(2, 100 + 1):
            contador = 0
            for z in range(2, y + 1):
                if y % z == 0:
                    contador = contador + 1

            if contador == 1:
                lista_Primos.append(y)

        print("Los numeros primos son: ", lista_Primos)

    else:
        print("Eleccion no valida")

if __name__ == "__main__":
    detector_primos()