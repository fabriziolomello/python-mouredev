#1. Crea un diccionario con las claves name, age, y country, 
#asignando valores a cada una. Imprime el diccionario. 
persona = {
    "name": "Fabrizio",
    "age": 28,
    "country": "Argentina"
}
print(persona)

#2. Accede al valor de la clave name en el diccionario. 
print(persona["name"])
 
#3. Añade una nueva clave job con el valor "Programador" al 
#diccionario del punto anterior. Imprime el diccionario 
#actualizado. 
persona["job"] = "Programador"
print(persona)
 
#4. Modifica el valor de la clave age en el diccionario para 
#que sea 38. Imprime el diccionario actualizado. 
persona["age"] = 38
print(persona)
 
#5. Elimina la clave country del diccionario e imprime el 
#diccionario resultante. 
del persona["country"]
print(persona)

 
#6. Crea un diccionario donde las claves sean números del 1 
#al 5 y los valores sean sus cuadrados (ejemplo: 1: 1, 2: 
#4, ...). 
cuadrados = {x: x**2 for x in range(1, 6)}
print(cuadrados)
 
#7. Verifica si la clave age está presente en el diccionario 
#{"name": "Brais", "age": 37, "country": "Galicia"}. 
dic = {"name": "Brais", "age": 37, "country": "Galicia"}
print("age" in dic)
 
#8. Imprime solo las claves del diccionario.
print(persona.keys()) 
 
#9. Convierte las claves del diccionario en una lista e 
#imprime la lista resultante. 
lista_claves = list(persona.keys())
print(lista_claves)

#10. Crea un nuevo diccionario a partir de una lista de 
#claves ["name", "age", "job"] usando fromkeys(), 
#asignando a todas las claves el valor "Desconocido".
claves = ["name", "age", "job"]
nuevo_dic = dict.fromkeys(claves, "Desconocido")
print(nuevo_dic)