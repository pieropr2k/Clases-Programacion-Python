# numero perfecto
n = int(input("Ingrese un numero: "))

suma_divisores = 0

for i in range(1, int(n/2) + 1):
    if n % i == 0:
        suma_divisores += i

print("Suma divisores: ", suma_divisores)

if suma_divisores == n:
    print("El número es perfecto")
else:
    print("El número NO es perfecto")