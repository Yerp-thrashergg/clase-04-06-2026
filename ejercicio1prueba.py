cantidad_de_ingenieros = int(input("Ingrese una cantidad de ingenieros:\n>"))
contador_senior = 0
contador_junior = 0
for i in range(cantidad_de_ingenieros):
    nombre = input("Nombre del ingeniero:\n>")
    nivel_tecnico = int(input("Ingrese nivel del ingeniero:\n>"))
    if nivel_tecnico > 45:
        contador_senior += 1
    else:
        contador_junior += 1
print(f"¡El instituto cuenta con {contador_senior} ingenieros senior y {contador_junior} ingenieros junior!")