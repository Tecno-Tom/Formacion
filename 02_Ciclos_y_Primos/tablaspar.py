# Hernandez Gaitan Tomas Damian, numero de control 26213468

def tabla_par_impar():
    print("\n--- Tabla de Multiplicar (Par/Impar) ---")
    print("¿Cual tabla le gustaria ver? (1-10)")
    elec = int(input("Ingrese la tabla que le gustaria visualizar: "))

    print(f"\nTabla del {elec}:")
    for i in range(1, 11):
        resultado = elec * i
        if resultado % 2 == 0:
            print(f"{elec} x {i} = {resultado} (es par)")
        else:
            print(f"{elec} x {i} = {resultado} (es impar)")

if __name__ == "__main__":
    tabla_par_impar()