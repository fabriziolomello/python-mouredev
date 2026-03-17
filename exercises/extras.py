"""1.	Declara una variable numero con el valor 10 y otra texto con el valor "Python". Imprime en una sola línea:
El número es 10 y la palabra es Python"""
num = 10
text = 'Python'
print ('el numero es ' + str(num) + ' y la palbra es ' + text)

print('----')

"""2.	Pide al usuario su nombre y su edad con input(). Muestra un mensaje que diga:
Hola <nombre>, el año que viene tendrás <edad+1> años."""
#nombre = input('como es tu nombre\n')
#edad = int(input('cual es tu edad\n'))
#print(f'Hola {nombre}, el año que viene tendras {edad+1}')

print('----')

"""3.	Declara dos números y muestra por pantalla:
	•	La suma
	•	La resta
	•	La multiplicación
	•	El resultado de dividir el mayor entre el menor"""
num1 = 6
num2 = 8
print(f'la suma de {num1} + {num2} es {num1 + num2}')
print(f'la resta de {num1} - {num2} es {num1 - num2}')
print(f'la multiplicacion de {num1} * {num2} es {num1 * num2}')
mayor = max(num1, num2)
menor = min(num1, num2)
print(f'La división entre ({mayor} y {menor}) es {mayor / menor}')

print('----')

"""4.	Crea una variable con el texto "Aprendiendo Python es divertido".
	•	Muestra cuántos caracteres tiene.
	•	Muestra las 5 primeras letras.
	•	Convierte todo el texto a mayúsculas."""
cadena = 'Aprender Python es divertido'
print(f'tiene {len(cadena)} caracteres')
print(cadena[0:5])
print(cadena.upper())

print('----')

"""	5.	Crea una cadena con tu nombre completo y usa len() para mostrar cuántos 
caracteres tiene, sin contar los espacios."""
nombre_completo = "Fabrizio Lomello"
sin_espacios = nombre_completo.replace(" ", "")
print("Cantidad de caracteres sin espacios:", len(sin_espacios))

"""6.	Declara una cadena "1234". Convierte el valor a número entero y súmale 6. 
Imprime el resultado y su tipo de dato."""
numeros = '1234'
num_nuevo = int(numeros) + 6
print(num_nuevo)
print(type(num_nuevo)) 

print('----')

"""	7.	Escribe un programa que pida al usuario dos palabras y 
luego muestre cuál de las dos tiene más caracteres."""
# Pedimos dos palabras
palabra1 = input("Ingresa la primera palabra: ")
palabra2 = input("Ingresa la segunda palabra: ")

# Comparamos las longitudes
if len(palabra1) > len(palabra2):
    print(f"La palabra '{palabra1}' tiene más caracteres ({len(palabra1)}).")
elif len(palabra2) > len(palabra1):
    print(f"La palabra '{palabra2}' tiene más caracteres ({len(palabra2)}).")
else:
    print("Ambas palabras tienen la misma cantidad de caracteres.")
    
print('----')
"""	8.	Declara una variable con la palabra "python".
	•	Imprímela invertida.
	•	Repite la palabra 5 veces en una sola línea."""
palabra = 'python'
print(palabra[::-1]*5)

"""9.	Declara una variable booleana que sea True si tu edad 
(guardada en otra variable) es mayor o igual a 18, y False en caso 
contrario. Imprime el resultado."""
edad = int(input("Ingresa tu edad: "))
es_mayor = edad >= 18
print("¿Es mayor de edad?", es_mayor)

"""	10.	Verifica si la cadena "programar" contiene la letra "g". 
Muestra un mensaje confirmando si está o no."""
texto = "programar"
print("g" in texto)   # devuelve True o False directamente

