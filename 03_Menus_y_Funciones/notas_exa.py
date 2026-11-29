print("Notas")
# Hernandez Gaitan Tomas Damian, numero de control 26213468

Not = int(input("Ingrese su nota (0-100): "))

if Not >= 90:
    print("Su calificacion es", Not, "usted obtuvo A")
elif Not >= 80:
    print("Su calificacion es", Not, "usted obtuvo B")
elif Not >= 70:
    print("Su calificacion es", Not, "usted obtuvo C")
elif Not >= 60:
    print("Su calificacion es", Not, "usted obtuvo D")
else:
    print("Su calificacion no es aprobatoria, usted obtuvo F")