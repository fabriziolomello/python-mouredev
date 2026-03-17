#1. Crea un set con los números del 1 al 5 e imprímelo. 
numeros = {1, 2, 3, 4, 5}
print(numeros)

#2. Añade el número 6 al set {1, 2, 3, 4, 5} e imprímelo. 
numeros = {1, 2, 3, 4, 5}
numeros.add(6)
print(numeros)

#3. Intenta añadir el número 5 al set {1, 2, 3, 4, 5} 
#nuevamente. ¿Qué sucede? 
numeros = {1, 2, 3, 4, 5}
numeros.add(5)
print(numeros)

#4. Verifica si el número 3 está en el set {1, 2, 3, 4, 5} e 
#imprime el resultado. 
numeros = {1, 2, 3, 4, 5}
print(3 in numeros)

#5. Elimina el número 4 del set {1, 2, 3, 4, 5} e imprime el 
#set resultante. 
numeros = {1, 2, 3, 4, 5}
numeros.remove(4)
print(numeros)

#6. Usa el método clear() para vaciar un set y luego imprime 
#su longitud. 
numeros = {1, 2, 3, 4, 5}
numeros.clear()
print(len(numeros))

#7. Convierte el set {"manzana", "naranja", "plátano"} en 
#una lista e imprime el primer elemento de la lista. 
frutas = {"manzana", "naranja", "plátano"}
lista_frutas = list(frutas)
print(lista_frutas[0])

#8. Realiza la unión de dos sets: {1, 2, 3} y {4, 5, 6}, e 
#imprime el set resultante. 
a = {1, 2, 3}
b = {4, 5, 6}
union = a.union(b)
print(union)

#9. Calcula la diferencia entre los sets {1, 2, 3, 4} y {3, 
#4, 5, 6} e imprime el resultado. 
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
diferencia = a.difference(b)
print(diferencia)

#10. Elimina un set llamado my_set usando del y luego 
#intenta imprimirlo para ver el resultado.
my_set = {1, 2, 3}
del my_set
print(my_set)