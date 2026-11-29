import meteoros1
import meteoros2
import meteoros3
import meteoro4
import meteoros5

def menu_principal():
    while True:
        print("\n=== MENÚ DE ASTEROIDES NASA ===")
        print("[1] Datos importantes")
        print("[2] Asteroides más peligrosos")
        print("[3] Acercamientos en 2026")
        print("[4] Diámetro promedio")
        print("[5] Salir")
        
        opcion = int(input("Seleccione una opcion (usando los numeros): "))
        
        
        if opcion == 1:
            if meteoros1.datos_importantes() == False:
                break
        elif opcion == 2:
            if meteoros2.asteroides_peligrosos() == False:
                break
        elif opcion == 3:
            if meteoros3.acercamientos_2026() == False:
                break
        elif opcion == 4:
            if meteoro4.diametro_promedio() == False:
                break
        elif opcion == 5:
                    if meteoros5.resumen_aprox() == False:
                        break
        elif opcion == 6:
            print("bay...")
            break
        else:
            print("Opcion invalida. Solo escriba del 1 al 5.")

if __name__ == "__main__":
    menu_principal()