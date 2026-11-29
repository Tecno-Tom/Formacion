print("Calculadora de promedios")

ejecutado = True

while ejecutado:
    t_Alumnos = int(input("Ingrese el numero de alumnos:" ))
    proG = 0
    suma_promedioGen = 0
    for i in range (t_Alumnos): 
        n = input("Ingresa tu papu nombre: ")

        c1 = int(input("Ingrese su primera calificacion: " ))
        c2 = int(input("Ingrese su segunda calificacion: " ))
        c3 = int(input("Ingrese su tercera calificacion:" ))

        prom = (c1 + c2 + c3) / 3

        print(f"{n}, tu promedio es de: {prom:.2f}")
        suma_promedioGen += prom
    proG = suma_promedioGen / t_Alumnos 
    print(proG)

    continuar = input("¿Desea calcular otro grupo? (s/n): ")
    if continuar.lower() != 's':
        ejecutado = False
        print("¡Gracias por usar la calculadora, papu!")