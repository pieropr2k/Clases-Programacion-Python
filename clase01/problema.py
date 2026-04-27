
total_tienda1 = 0
total_tienda2 = 0
total_tienda3 = 0


max_tienda1 = 0
max_mes_tienda1 = 0

max_tienda2 = 0
max_mes_tienda2 = 0

max_tienda3 = 0
max_mes_tienda3 = 0

print("INGRESO DE VENTAS")

# Bucle de los 12 meses
for mes in range(0, 12):
    print(f"\nMes {mes + 1}:")

    venta1 = float(input("Tienda 1: "))
    venta2 = float(input("Tienda 2: "))
    venta3 = float(input("Tienda 3: "))

    # Mostrar ventas mensuales
    print(f"Ventas - T1: {venta1} | T2: {venta2} | T3: {venta3}")

    # Acumular ventas anuales
    total_tienda1 += venta1
    total_tienda2 += venta2
    total_tienda3 += venta3

    # Hallar maximo mensual de cada tienda
    if venta1 > max_tienda1:
        max_tienda1 = venta1
        max_mes_tienda1 = mes+1

    if venta2 > max_tienda2:
        max_tienda2 = venta2
        max_mes_tienda2 = mes+1

    if venta3 > max_tienda3:
        max_tienda3 = venta3
        max_mes_tienda3 = mes+1

# Mostrar maximo mensual de cada tienda
print("\nMAYOR VENTA MENSUAL POR TIENDA")
print("Tienda 1:", max_tienda1, "en el Mes ", max_mes_tienda1)
print("Tienda 2:", max_tienda2, "en el Mes ", max_mes_tienda2)
print("Tienda 3:", max_tienda3, "en el Mes ", max_mes_tienda3)

# Determinar la tienda con mayor venta anual (osea total)
print("\nMAYOR VENTA ANUAL")
if total_tienda1 > total_tienda2 and total_tienda1 > total_tienda3:
    print("La tienda con mayor venta anual es: Tienda 1")
elif total_tienda2 > total_tienda3:
    print("La tienda con mayor venta anual es: Tienda 2")
else:
    print("La tienda con mayor venta anual es: Tienda 3")

# Mostrar totales anuales
print("\nVentas anuales:")
print("Tienda 1:", total_tienda1)
print("Tienda 2:", total_tienda2)
print("Tienda 3:", total_tienda3)