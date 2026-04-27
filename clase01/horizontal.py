# Leer valores
A = int(input("Ingrese A: "))
B = int(input("Ingrese B: "))

suma = 0
contador = 0

print("Múltiplos de 3:", end=" ")

for i in range(A, B + 1):
    if i % 3 == 0:
        # hay que poner end = " " obligatoriamente, para imprimir horizontalmente
        print(i, end=" ")
        suma += i
        contador += 1

print("\nSuma de los múltiplos:", suma)
print("Cantidad de múltiplos:", contador)