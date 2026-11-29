def calcular_factorial(numero):
    if numero < 0 and numero > 25 :
        return "El factorial no está definido para números negativos o sobrepasa el limite establecido (25)."
    
    resultado = 1
    # Va multiplicando desde 1 hasta 'numero'
    for x in range(1, numero + 1):
        resultado *= x
        
    return resultado


if __name__ == "__main__":
    numero_usuario = int(input("Ingresa un número: "))
    res = calcular_factorial(numero_usuario)
    print(f"El factorial de {numero_usuario} es: {res}")