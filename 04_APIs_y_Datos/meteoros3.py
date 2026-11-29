from datos_nasa import asteroides_nasa

def acercamientos_2026():
    print ("\nAsteroides con acercamientos en 2026: ")
    for asteroide in asteroides_nasa:
        if 2026 in asteroide["close_approach_years"]:
            print (f'Nombre del asteroide: {asteroide["name"]}, '
                   f'su diametro es de: {asteroide["estimated_diameter_km"]} km '
                   f'y tendra un acercamiento en {asteroide["close_approach_years"]}')


    while True:
        eleccion = input("\n¿Deseas regresar al menú? [1] Sí, regresar [2] No, salir: ")
        if eleccion == "1":
            return True
        elif eleccion == "2":
            print("salve Mr Graso...")
            return False
        else:
            print("Opción inválida. Solo escribe 1 o 2.")

if __name__ == "__main__":
    acercamientos_2026()