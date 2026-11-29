def calculadora_basica():
    print("\n--- Calculadora Básica ---")
    ele = 0
    while ele < 5:
        print("\n[1] Suma")
        print("[2] Resta")
        print("[3] Multi")
        print("[4] Div")
        print("[5] Salir")

        ele = int(input("Seleccione una opcion: "))

        if ele == 1:
            while True:
                print("Ha seleccionado suma")
                num = float(input("Ingrese el primer valor: "))
                num2 = float(input("Ingrese el segundo valor: "))
                R = num + num2
                print("Su resultado es:", R)

                Selec = input("Desea volver del menu? [S] para si, [N] para cerrar, [E] para volver a sumar: ").lower()
                if Selec == "s":
                    break
                elif Selec == "e":
                    continue
                else:
                    print("gracias por usar el programa")
                    ele = 5 # Fuerzo la salida del ciclo principal
                    break

        elif ele == 2:
            while True:
                print("Ha seleccionado resta")
                num3 = float(input("Ingrese el primer valor: "))
                num4 = float(input("Ingrese el segundo valor: "))
                R = num3 - num4
                print("Su resultado es:", R)

                Selec = input("Desea volver del menu? [S] para si, [N] para cerrar, [E] para volver a restar: ").lower()
                if Selec == "s":
                    break
                elif Selec == "e":
                    continue
                else:
                    print("gracias por usar el programa")
                    ele = 5
                    break

        elif ele == 3:
            while True:
                print("Ha seleccionado multi")
                num5 = float(input("Ingrese el primer valor: "))
                num6 = float(input("Ingrese el segundo valor: "))
                R = num5 * num6
                print("Su resultado es:", R)

                Selec = input("Desea volver del menu? [S] para si, [N] para cerrar, [E] para volver a multiplicar: ").lower()
                if Selec == "s":
                    break
                elif Selec == "e":
                    continue
                else:
                    print("gracias por usar el programa")
                    ele = 5
                    break

        elif ele == 4:
            while True:
                print("Ha seleccionado Divi")
                num = float(input("Ingrese el primer valor: "))
                num2 = float(input("Ingrese el segundo valor: "))
                if num2 != 0:
                    R = num / num2
                    print("Su resultado es:", R)
                else:
                    print("Error: No se puede dividir entre cero.")

                Selec = input("Desea volver del menu? [S] para si, [N] para cerrar, [E] para volver a dividir: ").lower()
                if Selec == "s":
                    break
                elif Selec == "e":
                    continue
                else:
                    print("gracias por usar el programa")
                    ele = 5
                    break
        else:
            print("Gracias por usar el menu")
            print("leer este mensaje hace que usted tenga una deuda de 500 pesos, favor de pagar a Tomas Hernandez")
            break

if __name__ == "__main__":
    calculadora_basica()