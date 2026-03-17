
#1 imprime 'hola mundo' por consola

print('hola mundo')

#2 Escribe un comentario de una sola línea explicando qué hace el código del Ejercicio 1.

#imprime 'hola mundo'

#3Imprime tu nombre y edad en la misma línea utilizando la función print. 

nombre = "fabrizio"
edad = 28
print (f"mi nombres es {nombre} y tengo {edad} años")

#4 Usa la función type() para imprimir el tipo de dato de 
# una cadena de texto, un número entero y un número  decimal.

nombre = "fabrizio"
edad = 28
decimal = 5.5

print (type(nombre))
print (type(edad))
print (type(decimal))


#5 Escribe un comentario en varias líneas explicando qué  son los tipos de datos en Python.

"""
aca deberia hacer una explicacion pero no lo voy a hacer
"""

#6. Imprime el resultado de concatenar dos cadenas de texto, por ejemplo: "Hola" y "Mundo". 

primerCadena = "Hola"
SegundaCadena = "Mundo"
print (primerCadena+SegundaCadena)
 
#7. Crea una variable para almacenar tu nombre, otra para tu 
# edad, e imprime ambas en la misma línea. 

nombre = "fabrizio"
edad = 28
print (nombre+str(edad))
 
#8. Escribe un programa que solicite al usuario su nombre y 
# lo imprima junto con un saludo. 

nombre = input("ingresa tu nombre")
print("hola", nombre)
 
#9. Usa print() para mostrar el resultado de la suma de dos 
#números enteros y el tipo de dato resultante.

num1 = 5
num2 = 8
print(num1 + num2)

#10. Comenta el código del Ejercicio 9, y explica qué 
#hace cada línea usando comentarios de una sola línea.

# Suma dos nÃºmeros enteros.
# Imprime el resultado de la suma.

# ----------------------------------
# EJERCICIOS DE STRING (11 al 20)
# ----------------------------------

# 11. Crea una variable llamada mensaje con tu nombre completo e imprímela.

mensaje = "Fabrizio Lomello"
print(mensaje)

# 12. Imprime el tipo de dato de la variable mensaje.

print(type(mensaje))

# 13. Concatena las palabras "Python" y " es genial" e imprime el resultado.

print("python","es genial")

# 14. Crea dos variables: nombre y apellido.
# Imprime en una sola línea:
# Nombre completo: Nombre Apellido

nombre = "fabrizio"
apelllido = "lomello"
print(f"Mi nombres es {nombre} y mi apellido es {apelllido}")

# 15. Usa input() para pedirle al usuario su nombre.
# Luego imprime un saludo con ese nombre.

nombreUsuario = input("escribe tu nombre")
print(nombreUsuario)

# 16. Pide al usuario dos palabras por separado
# e imprímelas concatenadas con un espacio entre medio.

palabra1 = input("ingresa una palabra")
palabra2 = input("ingresa otra palabra")
print(palabra1,palabra2)

# 17. Crea una variable palabra.
# Imprime:
# - la palabra
# - su tipo de dato
# - la cantidad de caracteres que tiene

palabra = "fabrizio"
print(palabra)
print(type(palabra))
print(len(palabra))

# 18. Concatena un texto con un número usando str().
# Ejemplo de salida: Tengo 28 años

edad = 28
print("tengo "+ edad + " años")

# 19. Muestra por pantalla la frase:
# "Aprendiendo Python paso a paso"
# usando una sola variable.

frase = "Aprendiendo Python paso a paso"
print(frase)

# 20. Pide al usuario su nombre y su edad.
# Imprime un mensaje completo con ambos datos.



