def Shoushiling():
    print("Bienvenido al Shoushiling, Piedra, Papel o Tijeras")
    print("seleccione una opcion")
    print("[1] Piedra")
    print("[2] Papel")
    print("[3] Tijeras")

    print("Turno de jugador uno")
    Elec1 = int(input("Seleccione una opcion (usando los numeros):  "))

    print("Turno de jugador dos")
    Elec2 = int(input("Seleccione una opcion (usando numeros): "))

    if (Elec1 < 1 or Elec1 > 3) or (Elec2 < 1 or Elec2 > 3):
        print("Opcion invalida. Solo escriba 1, 2 o 3.")
    elif Elec1 == Elec2:
        print("Empate")
    elif (Elec1 == 1 and Elec2 == 3) or (Elec1 == 2 and Elec2 == 1) or (Elec1 == 3 and Elec2 == 2):
        print("Gana jugador uno")
    else:
        print("Gana jugador dos")

if __name__ == "__main__":
    Shoushiling()