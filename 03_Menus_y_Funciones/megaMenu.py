# Importando las funciones desde cada archivo
from chatarrero import chatarrero
from IMC import calcular_imc
from shoushiling import Shoushiling
from Numero_Primo import detector_primos
from Numeros_primos import numeros_pares
from cotizador import cotizador_equipo
from Menu2 import sub_menu_tablas_primos_negativos
from menu import calculadora_basica
from RFC import generar_rfc_interactivo
from tablaspar import tabla_par_impar

def mega_menu():
    while True:
        print("\n" + "="*45)
        print("              M E G A   M E N U")
        print("="*45)
        print("[1] Chatarrero (Evaluacion de autos)")
        print("[2] Calcular IMC")
        print("[3] Shoushiling (Piedra, Papel o Tijeras)")
        print("[4] Detector de Numeros Primos")
        print("[5] Generador de Numeros Pares")
        print("[6] Cotizador de Equipos")
        print("[7] Submenu (Tablas, Rango de primos, etc.)")
        print("[8] Calculadora Basica")
        print("[9] Generador de RFC")
        print("[10] Tabla de multiplicar (Par/Impar)")
        print("[11] Salir del programa")
        print("="*45)
        
        try:
            opcion = int(input("Seleccione una opcion (1-11): "))
        except ValueError:
            print("Entrada no valida. Escriba un numero.")
            continue

        if opcion == 1:
            chatarrero()
        elif opcion == 2:
            calcular_imc()
        elif opcion == 3:
            Shoushiling()
        elif opcion == 4:
            detector_primos()
        elif opcion == 5:
            numeros_pares()
        elif opcion == 6:
            cotizador_equipo()
        elif opcion == 7:
            sub_menu_tablas_primos_negativos()
        elif opcion == 8:
            calculadora_basica()
        elif opcion == 9:
            generar_rfc_interactivo()
        elif opcion == 10:
            tabla_par_impar()
        elif opcion == 11:
            print("Gracias por usar el Mega Menu! Hasta luego.")
            break
        else:
            print("Opcion no valida. Intente nuevamente.")

if __name__ == "__main__":
    mega_menu()