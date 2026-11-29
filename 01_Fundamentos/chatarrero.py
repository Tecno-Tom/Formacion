def chatarrero():
    print("Chatarrero")
    ano_car = int(input("Ingrese el año del auto:\n"))
    peso_car = float(input("Ingrese el peso del auto (en Kg):\n"))

    if (ano_car >= 2020):
        if (peso_car >= 1500):
            print("su auto tiene un precio de $800")
            print("Su auto es del", ano_car, "Y pesa", peso_car, "Kg")
        elif (peso_car >=1000):
            print("su auto tiene un precio de $650")
            print("Su auto es del", ano_car, "Y pesa", peso_car, "Kg")
        else: 
            print("su auto tiene un precio de $500")
            print("Su auto es del", ano_car, "Y pesa", peso_car, "Kg")

    elif (ano_car >= 2010):
        if (peso_car >= 1500):
            print("su auto tiene un precio de $700")
            print("Su auto es del", ano_car, "Y pesa", peso_car, "Kg")
        elif (peso_car >=1000):
            print("su auto tiene un precio de $550")
            print("Su auto es del", ano_car, "Y pesa", peso_car, "Kg")
        else: 
            print("su auto tiene un precio de $400")
            print("Su auto es del", ano_car, "Y pesa", peso_car, "Kg")

    else:
        if (peso_car >= 1500):
            print("su auto tiene un precio de $500")
            print("Su auto es del", ano_car, "Y pesa", peso_car, "Kg")
        elif (peso_car >=1000):
            print("su auto tiene un precio de $400")
            print("Su auto es del", ano_car, "Y pesa", peso_car, "Kg")
        else: 
            print("su auto tiene un precio de $300")
            print("Su auto es del", ano_car, "Y pesa", peso_car, "Kg")

# Esto permite que el programa se ejecute de forma independiente
if __name__ == "__main__":
    chatarrero()