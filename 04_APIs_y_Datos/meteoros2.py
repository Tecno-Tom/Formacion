from datos_nasa import asteroides_nasa

def asteroides_peligrosos():
    print ("\nAsteroides más peligrosos: ")
    for asteroide in asteroides_nasa:
        if asteroide["is_potentially_hazardous"] == True:
            print(f'Nombre del asteroide: {asteroide["name"]} y su diametro es de: {asteroide["estimated_diameter_km"]}')

    
    while True:
        eleccion = input("\n¿Deseas regresar al menú? [1] Sí, regresar [2] No, salir: ")
        if eleccion == "1":
            return True
        elif eleccion == "2":
            print("Adios papu...")
            return False
        else:
            print("Opción inválida. Solo escribe 1 o 2.")

if __name__ == "__main__":
    asteroides_peligrosos()