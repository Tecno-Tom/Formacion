from datos_nasa import asteroides_nasa

def resumen_aprox():
    print ("Aproximaciones")

    resum_asteroides={}


    for asteroide in asteroides_nasa:
        clave_id = asteroide["id"]
        resum_asteroides[clave_id] = asteroide["name"], len(asteroide["close_approach_years"])

    print(resum_asteroides)

    while True:
        eleccion = input("\n¿Deseas regresar al menú? [1] Sí, regresar [2] No, salir: ")
        if eleccion == "1":
            return True
        elif eleccion == "2":
            print("Saliendo de la ejecución...")
            return False
        else:
            print("Opción inválida. Solo escribe 1 o 2.")

if __name__ == "__main__":
    resumen_aprox()