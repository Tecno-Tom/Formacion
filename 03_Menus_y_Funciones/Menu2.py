def tablas(valor):
    res = 0
    for x in range(1, 11):
        res = valor * x
        print(f"{valor} x {x} = {res}")

def es_primo(numero):
    if numero < 2:
        return False
    for i in range(2, int(numero**0.5) + 1):
        if numero % i == 0:
            return False
    return True

def Primos(valor1, valor2):
    inicio = min(valor1, valor2)
    fin = max(valor1, valor2)
    hay_primos = False
    for x in range(inicio, fin + 1):
        if es_primo(x):
            print(f"{x} es primo")
            hay_primos = True
        else:
            print(f"{x} no es primo")

def negativo():
    print("Ingrese un valor no negativo")
    valor3 = int(input())
    while valor3 < 0:
        print("La has liado")
        valor3 = int(input("Ingresa un valor valido pai: "))

def sub_menu_tablas_primos_negativos():
    ejecutado = True
    while ejecutado:
        print("\n--- Submenú Tablas, Primos y No Negativos ---")
        print("[1] para ir a las tablas de multiplicar")
        print("[2] para ir a un rango de numeros primos")
        print("[3] Ingresar numeros no negativos")
        print("[4] Regresar al menú principal")
        elec = int(input("Seleccione una opcion: "))

        if elec == 1:
            while True:
                valor = int(input("Ingrese la tabla que desea ver: "))
                tablas(valor)

                print("[1] para ir al menu")
                print("[2] para ver nueva tabla")
                print("[3] para salir")

                e = int(input("Desea ver otra tabla?: "))
                if e == 1:
                    break
                elif e == 2:
                    continue
                else:
                    print("Regresando...")
                    ejecutado = False
                    break

        elif elec == 2:
            while True:
                v1 = int(input("Ingrese 1er valor: "))
                v2 = int(input("Ingrese 2do valor (fin del rango): "))
                Primos(v1, v2)

                print("[1] para ir al menu")
                print("[2] para ver nueva tabla")
                print("[3] para salir")

                e = int(input("Desea ver otra tabla?: "))
                if e == 1:
                    break
                elif e == 2:
                    continue
                else:
                    print("Regresando...")
                    ejecutado = False
                    break

        elif elec == 3:
            while True:
                negativo()

                print("[1] para ir al menu")
                print("[2] para ver nueva tabla")
                print("[3] para salir")

                e = int(input("Desea ver otra tabla?: "))
                if e == 1:
                    break
                elif e == 2:
                    continue
                else:
                    print("Regresando...")
                    ejecutado = False
                    break
        elif elec == 4:
            break
        else:
            print("La has liado parda")
            break

if __name__ == "__main__":
    sub_menu_tablas_primos_negativos()