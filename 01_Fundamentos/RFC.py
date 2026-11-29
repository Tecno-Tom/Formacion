def quitar_acentos(texto):
    #Reemplaza las vocales con acento por vocales normales.
    reemplazos = {'Á': 'A', 'É': 'E', 'Í': 'I', 'Ó': 'O', 'Ú': 'U'}
    for acentuada, normal in reemplazos.items():
        texto = texto.replace(acentuada, normal)
    return texto

def limpiar_palabra(texto):
    #Pasa a mayúsculas, quita acentos y elimina conectores como 'DE' o 'LA'.
    texto = quitar_acentos(texto.upper())
    palabras = texto.split()
    
    # Lista de conectores que el SAT ignora
    ignorados = ["DE", "LA", "LAS", "LOS", "DEL", "Y", "MC", "MAC", "VON"]
    
    # Filtrar las palabras que no estén en la lista de ignorados
    palabras_validas = [p for p in palabras if p not in ignorados]
    return palabras_validas

def obtener_primera_vocal_interna(palabra):
    """Busca la primera vocal empezando desde la segunda letra."""
    vocales = "AEIOU"
    # Iterar índice 1 (saltando la primera letra)
    for letra in palabra[1:]:
        if letra in vocales:
            return letra
    return "X" # Si por alguna razón no hay vocales

def calcular_rfc(nombre, ap_paterno, ap_materno, anio, mes, dia):
    # 1. Limpiar los datos
    nombres = limpiar_palabra(nombre)
    paterno = limpiar_palabra(ap_paterno)
    materno = limpiar_palabra(ap_materno)
    
    # 2. Regla de José y María
    nombre_a_usar = nombres[0]
    if len(nombres) > 1 and nombre_a_usar in ["JOSE", "MARIA"]:
        nombre_a_usar = nombres[1]
        
    # 3. Construir las primeras 4 letras
    letra1 = paterno[0][0] 
    letra2 = obtener_primera_vocal_interna(paterno[0])
    
    # Si no tiene apellido materno (lista vacía), se usa 'X'
    letra3 = materno[0][0] if len(materno) > 0 else "X" 
    
    letra4 = nombre_a_usar[0]
    
    letras_rfc = letra1 + letra2 + letra3 + letra4
    
    # 4. Regla de palabras altisonantes (lista reducida como ejemplo)
    malas_palabras = ["BUEY", "CACA", "CAGA", "CAKA", "COGE", "COJO", "FETO", 
                      "JOTO", "KACA", "KACO", "KAGA", "KAGO", "MAMO", "MEAR", 
                      "MEAS", "MEON", "MION", "PEDA", "PEDO", "PENE", "PUTA", 
                      "PUTO", "QULO", "RATA", "RUIN"]
                      
    if letras_rfc in malas_palabras:
        # Cambiar la última letra por X usando slicing
        letras_rfc = letras_rfc[:3] + "X"
        
    # 5. Armar la fecha (YYMMDD)
    fecha_rfc = str(anio)[-2:] + str(mes).zfill(2) + str(dia).zfill(2)
    
    homoclave = "XXX"
    
    return letras_rfc + fecha_rfc + homoclave

def generar_rfc_interactivo():
    print("\n=== Generador de RFC ===")
    nombre = input("Ingrese su(s) nombre(s): ")
    ap_paterno = input("Ingrese su apellido paterno: ")
    ap_materno = input("Ingrese su apellido materno (o deje vacío si no tiene): ")
    anio = int(input("Ingrese su año de nacimiento (ej. 2007): "))
    mes = int(input("Ingrese su mes de nacimiento (1-12): "))
    dia = int(input("Ingrese su día de nacimiento (1-31): "))
    
    rfc_gen = calcular_rfc(nombre, ap_paterno, ap_materno, anio, mes, dia)
    
    print(f"\nEl RFC generado es: {rfc_gen}")

if __name__ == "__main__":
    generar_rfc_interactivo()