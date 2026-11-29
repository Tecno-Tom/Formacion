from datos_nasa import asteroides_nasa


def diametro_promedio():
    print ("\nDiámetro promedio de los meteoros: ")
    sum_dia = 0
    for asteroide in asteroides_nasa:
        sum_dia += asteroide["estimated_diameter_km"]
    R = sum_dia / len(asteroides_nasa)
    print(f'El diametro promedio de los asteroides es de {R}')

    
    while True:
        eleccion = input("\n¿Deseas regresar al menú? [1] Sí, regresar [2] No, salir: ")
        if eleccion == "1":
            return True
        elif eleccion == "2":
            print("te recomiendo ver jojos, digo adios papu...")
            return False
        else:
            print("Opción inválida. Solo escribe 1 o 2.")

if __name__ == "__main__":
    diametro_promedio()