#Listas:
mascotas = []

#comandos de listas:
#lista.append(valor): Agrega un valor al final de la lista
mascotas.append("cholito")
mascotas.append("dino")
mascotas.append("chimuelo")
#lista.insert(posicion, valor): inserta el valor en la posición 
mascotas.insert(0,"firulais")
mascotas.insert(4,"pluto")
print (mascotas) #no es para nada recomendado
#Quero ver los valores de la lista:
print(mascotas[0])
print(mascotas[1])
print(mascotas[2])
print(mascotas[3])
print(mascotas[4])
for i in range(len(mascotas)):
    print(mascotas [i])
#nombre_lista.pop(posicion): elimina un valor de acuerdo al valor de la posicion.
mascotas.pop(0)
mascotas.pop(0)
#nombre_lista.remove(valor): elimina el valor de acuerdo al valoro la primera coincidencia.
mascotas.remove("chimuelo")
print(mascotas)
#Para modificar el valor de una lista se realiza lo siguiente:
mascotas[1] = "Doug"
print (mascotas)
#Buscar un valor de una lista:
for i in range (len(mascotas)):
    if "Doug" == mascotas[i]:
        print(f"Doug existe en la posicion {i+1}")
        mascotas.pop(i)
#Create
#Read
#Update
#Delete
#CRUD