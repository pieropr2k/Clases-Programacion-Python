import random

# Aleatorio.py
# Numero aleatorio producido por randint() y uniform().
# Generando un número entero
#x = random.randint(-5, 10)
x = random.randint(2, 10)
print("El valor aleatorio es:",x)
# Generando un número decimal (de punnto flotante)(floats)
y = random.uniform(-10.5, 10)
print("El valor aleatorio es:",y)






# Problema 3


# horizontal
print("hola", end=" ")
print()
print("chau")

# Problema 7
n_total = 20
cont = 1
while cont <= 20:
    num = random.randint(1, 6)
    print(num, end= "          ") # 10 espacios
    # divides entre 5 
    if (cont % 5 == 0): # esto da el residuo
        print() #salto de linea
    cont = cont + 1




"""
import random

max_temp = 0.0
contador = 1

num_veces = 12*2

while contador <= num_veces:
    temp = random.uniform(35.0, 40.0) 
    print(f"{temp:.2f}", end="  ") # para mostrar horizontalmente
    
    if temp > max_temp:
        max_temp = temp
    
    contador += 1

print("\nTemperatura maxima:", max_temp)
if max_temp > 38.5:
    print("RIESGO: Desnaturalización de proteínas")

"""