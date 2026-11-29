print("Ciclo while positivo")
# Hernandez Gaitan Tomas Damian, numero de control 26213468
print("Si su numero es negativo o cero, el programa lo detectara y terminara.\n")

Num = int(input("Ingrese un numero: "))
contador = 0

while Num > 0:
    contador += 1
    Num = int(input("Ingrese un numero: "))

print(f"\nIngreso {contador} numero(s) positivo(s).")

if Num < 0: 
    print("Su numero final es negativo.")
else:
    print("Su numero final es 0.")