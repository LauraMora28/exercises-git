# Ejercicio 1 WHILE
'''
ahorro = 250000
ahorro_mensual = 150000
mes = 0
while ahorro <= 1200000:
    mes = mes+1
    ahorro = ahorro + ahorro_mensual
print("Haz logrado tu objetivo en: ", mes) 
'''
#   Ejercicio 2 WHILE
'''presupuesto = 300000
acumulador = 0
while presupuesto > 0:
    gastos =int(input("¿Cuanto dinero necesitas? "))
    presupuesto = presupuesto - gastos
    acumulador = acumulador + gastos
    print("Dinero restante: ", presupuesto )
print("Total de cuanto gastaste: ", acumulador)'''

#Ejercicio 3 WHILE
'''suma = 0
contador = 0
calificacion = int(input("Calificación (1-5, 0 para terminar): "))

while calificacion != 0:
    suma = suma + calificacion
    contador = contador + 1
    calificacion = int(input("Calificación (1-5, 0 para terminar): "))

print("Clientes encuestados:", contador)
print("Suma:", suma)

if contador > 0:
    print("Promedio:", suma / contador)'''

#Ejercicio 4 WHILE

'''saldo = 1000000
retiros = 0

retiro = int(input("Valor a retirar (0 para terminar): "))

while retiro != 0:
    if saldo - retiro >= 50000:
        saldo = saldo - retiro
        retiros = retiros + 1
        print("Retiro realizado.")
    else:
        print("Retiro rechazado: el saldo no puede quedar por debajo de $50.000.")

    retiro = int(input("Valor a retirar (0 para terminar): "))

print("Saldo final:", saldo)
print("Retiros realizados:", retiros)'''


#Ejercicio 1 FOR

''''suma = 0

for temperatura in 22, 24, 21, 25:
    print("Temperatura:", temperatura)
    suma = suma + temperatura
print("Temperatura promedio:", suma / 4)'''


#Ejercicio 2 FOR

'''total = 0

for precio in 25000, 18000, 42000, 15000, 30000:
    if precio >= 30000:
        precio_final = precio * 0.9
    else:
        precio_final = precio

    print("Precio original:", precio, "-> Precio final:", precio_final)
    total = total + precio_final

#Ejercicio 3 FOR
    
'''total = 0
dias_exceso = 0

for consumo in 420, 380, 450, 500, 390, 410, 460:
    total = total + consumo
    if consumo > 450:
        dias_exceso = dias_exceso + 1

promedio = total / 7

print("Consumo total:", total, "litros")
print("Promedio diario:", promedio, "litros")
print("Días que superaron los 450 litros:", dias_exceso)'''
print("Total a pagar:", total)'''

#Ejercicio 4 FOR

'''categorias = ["Transporte", "Alimentación", "Alojamiento", "Actividades"]
valores = [180000, 240000, 450000, 160000]

total = 0
mayor = 0
categoria_mayor = 0
posicion = 0

for valor in valores:
    print(categorias[posicion], ": $", valor)
    total = total + valor

    if valor > mayor:
        mayor = valor
        categoria_mayor = categorias[posicion]

    posicion = posicion + 1

print("Total de gastos: $", total)
print("Categoría con mayor gasto:", categoria_mayor, "($", mayor, ")")'''



