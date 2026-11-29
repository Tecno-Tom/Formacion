def cotizador_equipo():
    print("Cotizador y Clasificador")
    print("Coloque el Nombre de su equipo:")
    Name_Equipo = input().lower()

    print("Ingrese los partidos: ganados, empatados y perdidos")
    can_partidosGN = int(input("Ganados: "))
    can_partidosEM = int(input("Empatados: "))
    can_partidosPER = int(input("perdidos: "))

    print("Seleccione la categoria del equipo: [1] para estudiantil o [2] para libre")
    categoria = int(input("Opción: "))
    if  categoria == 1 or categoria == 2:
        cuota_base = 1000
        Partidos_totales = can_partidosGN + can_partidosEM + can_partidosPER
        Puntos_obtenidos = (can_partidosGN * 3) + can_partidosEM

        if Partidos_totales > 0:
            points_max = Partidos_totales * 3
            efectividad = round((Puntos_obtenidos / points_max) * 100,2)
            if (efectividad  >=70):
                if categoria == 1:
                    print("se le dara un descuento del 20%")
                    cuota_final = cuota_base * 0.80

                else:
                    print("se le dara un descuento del 10%")
                    cuota_final = cuota_base * 0.90
            else:
                print("no hay ningun descuento para su equipo")
                cuota_final = cuota_base

            if efectividad >= 85:
                clasificacion = "Excelente rendimiento - Clasificado a Liguilla"
            elif efectividad >= 60:
               clasificacion ="Buen rendimiento - En zona de repechaje"
            else:
                clasificacion ="Rendimiento bajo - Sin clasificación"
            
            print("========================================")
            print("Equipo:", Name_Equipo)
            print("========================================")
            print("puntos obtenidos", Puntos_obtenidos)
            print("========================================")
            print("Efectividad: ", efectividad)
            print("========================================")
            print("Estado: ", clasificacion)
            print("========================================")
            print("monto final a pagar: ", cuota_final)
            print("========================================")

        else: 
           print("no se cuenta con una efectividad o historial de juego del equipo")
    else: 
       print("La opción puesta no es valida, vuelva a intentarlo.")

if __name__ == "__main__":
    cotizador_equipo()