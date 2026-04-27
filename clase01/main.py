"""
# estado inicial
suma = 0
numero = 0

# cuenta de 2 en 2 hasta llegar al 12, y calcula la sumatoria hasta el 12

while numero <= 12:
    #num = float(input("Ingrese un número: "))

    # suma = 0 + 0 = 0 -> ciclo 1 (suma = 0)  |   numero = 0 + 2 = 2
    # ciclo 2 : suma = 0 + 2 = 2 | numero = 2 + 2 = 4
    # ciclo 3 : suma = 2 + 4 = 6 | numero = 4 + 2 = 6
    # ciclo 4 : suma = 6 + 6 = 12 | numero =
   
    suma = suma + numero
    print("numero:", numero)
    numero = numero + 4 # de esto se depende para NO hacer un bucle infinito
    
print("La suma total es:", suma)
"""
# i = 0, 1, 2, 3, 4, 5, 6
i = 0
while i <= 6:
    # 0 
    # 1 
    # 2
    i = i + 1
    print("Vez numero:", i)

print("numero de veces:", i)




# Problema 4

numero = 96 # numero inicial
suma_de_todos_los_numeros = 0
#promedio = suma_de_todos_los_numeros / numero_de_elementos
contador_de_elementos = 0 # <- este es el numero de elementos

while numero >= 0:
    # suma = 0 + 96 = 96- ciclo 1
    # suma = 96 + 94 - ciclo 2
    # suma de todos los numeros
    suma_de_todos_los_numeros = suma_de_todos_los_numeros + numero
    # numero = 96 - 2 = 94
    
    # numero decreciendo de 2 en 2
    numero = numero - 2
    contador_de_elementos = contador_de_elementos + 1

print("La suma total es:", suma_de_todos_los_numeros)
print("El contador de elementos es:", contador_de_elementos)

#promedio = suma_de_todos_los_numeros / numero_de_elementos

promedio = suma_de_todos_los_numeros / contador_de_elementos
print("El promedio es:", promedio)


while False:
  print("holaaa causa")

"""
flag = True
i = 0
limite = 10
while flag == True:
    print("Sigo ejecutando 10 veces")
    i = i + 1
    if (i == limite):
      print("Salgo del ciclo")
      flag = False



## MAS INTELIGENTE :)

# Break
flag = True
i = 0
limite = 10
while flag == True:
    print("Sigo ejecutando 10 veces")
    i = i + 1
    if (i == limite):
      print("Salgo del ciclo")
      break
      
"""


#Marco mide 1,50m y crece 2 centímetros por año, mientras que, Julia mide 1,10m y crece
#3 centímetros por año. Implemente un algoritmo que calcule e imprima cuantos años serán
#necesarios para que la estatura de Julia sea mayor a la de Marco.

marco = 150 #(cm)
julia = 110 #(cm)

print("\nESTATURA INICIAL")

print("Marco:", marco, "cm")
print("Julia:", julia, "cm")

contador = 0 #(años)
##  20 <= 19
while (julia <= marco):
    # serie de eventos
    marco = marco + 2
    julia = julia + 3
    # para saber cuantos años se necesitan, hay que contar cada vez que se ejecuta el ciclo
    contador = contador + 1

print("Años necesarios para que Julia sea mayor a Marco:", contador)
print("Julia mide:", julia, "cm")
print("Marco mide:", marco, "cm")