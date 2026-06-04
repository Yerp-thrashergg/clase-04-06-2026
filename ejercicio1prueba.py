nombres = []
niveles = []
while True:
    try:
        cantidad_de_ingenieros = int(input("Ingrese una cantidad de ingenieros:\n>"))
        if cantidad_de_ingenieros > 0:
            break
        else:
            print ("ERROR! Debes de ingresar una opción válida.")
    except:
        print ("ERROR! Debes de ingresar una opción válida.")
contador_senior = 0
contador_junior = 0
for i in range(cantidad_de_ingenieros):
    while True:
        nombre = input("Nombre del ingeniero:\n>")
        if len(nombre) >=6 and " " not in nombre:
            break
        else:
            print ("ERROR! el nombre debe tener al menos 6 caracteres y no contener espacios.")
    while True:
        try:
            nivel_tecnico = int(input("Ingrese nivel del ingeniero:\n>"))
            if nivel_tecnico > 0:
                break
            else:
                print ("ERROR! Ingrese un nivel entero positivo válido.")
        except:
            print ("ERROR! Ingrese un nivel entero positivo válido.")
    #Bloque de guardado de datos
    nombres.append(nombre)
    niveles.append(nivel_tecnico)
    #Finaliza el bloque de guardados
    if nivel_tecnico > 45:
        contador_senior += 1
    else:
        contador_junior += 1
print(f"¡El instituto cuenta con {contador_senior} ingenieros senior y {contador_junior} ingenieros junior!")
for x in range(cantidad_de_ingenieros):
    print (f"Ingeniero N°{x+1}: {nombres[x]} - Nivel: {niveles[x]}")