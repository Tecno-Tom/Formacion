def calcular_imc():
    peso = float(input("ingresa tu peso en Kg: "))
    estatura = float(input("ingresa tu altura en Metros: "))

    IMC = peso / (estatura ** 2)

    if (IMC <= 18.5):
        print ("Tu IMC es", IMC, "bajo peso")
    # Nota: Cambié el 'or' por 'and', ya que de lo contrario siempre daría verdadero.
    elif (IMC >= 18.5 and IMC < 25):
        print ("Tu IMC es", IMC, "su peso es saludable")
    elif (IMC >= 25 and IMC < 30):
        print("Tu IMC es", IMC, "sobre peso")
    else: 
        print("Tu IMC es", IMC, "Obecidad")

if __name__ == "__main__":
    calcular_imc()