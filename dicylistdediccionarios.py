""" Actualización de ficha de producto financiero:
Crea un diccionario llamado cuenta con tres claves: "titular" ("Andrés"), "saldo" (1800000) y 
"bloqueada" (False).
Simula un retiro de $350,000 actualizando directamente el valor dentro del diccionario.
Agrega una nueva clave llamada "ultimo_movimiento" con el texto "Retiro cajero".
Imprime el diccionario completo y luego imprime únicamente el nuevo saldo. """

cuenta = {
    "titular": "Andres",
    "saldo":  1800000,
    "bloqueada": False
}

cuenta["saldo"] = cuenta["saldo"] - 350000
cuenta["ultimo_movimiento"] = "Retiro cajero" 

print(cuenta)
print(cuenta["saldo"])

""" Análisis de cartera vencida (Lista de diccionarios):
Tienes la siguiente base de datos de clientes en mora:

Python
clientes = [
    {"nombre": "Marta", "saldo_mora": 450000, "dias": 12},
    {"nombre": "Jorge", "saldo_mora": 2100000, "dias": 65},
    {"nombre": "Elena", "saldo_mora": 950000, "dias": 35},
    {"nombre": "Pedro", "saldo_mora": 3200000, "dias": 90}
]
Recorre la lista para calcular la suma total del dinero en mora únicamente de los clientes 
que lleven más de 30 días de atraso, e imprime tanto el nombre de cada cliente que cumple esa condición
como el total acumulado al final. """

clientes = [
    {"nombre": "Marta", "saldo_mora": 450000, "dias": 12},
    {"nombre": "Jorge", "saldo_mora": 2100000, "dias": 65},
    {"nombre": "Elena", "saldo_mora": 950000, "dias": 35},
    {"nombre": "Pedro", "saldo_mora": 3200000, "dias": 90}
]

suma_clientes = 0
total = 0
for cliente in clientes:
    total = total + cliente["saldo_mora"]
    if cliente["dias"] > 30:
        print(cliente["nombre"])
        suma_clientes = suma_clientes + cliente["saldo_mora"]


print(suma_clientes)
print(total)

""" Distribución de canales de atención (Conteo de frecuencias):
El banco registró el canal usado en las últimas 8 transacciones:
canales = ["App", "Cajero", "App", "Sucursal", "App", "Web", "Cajero", "App"]
Usa un diccionario inicialmente vacío para contar cuántas transacciones se hicieron por cada 
canal e imprime el resumen final. """

canales = ["App", "Cajero", "App", "Sucursal", "App", "Web", "Cajero", "App"]
transacciones = {}

for canal in canales:
    if canal in transacciones:
        transacciones[canal] = transacciones[canal] + 1
    else:
        transacciones[canal] = 1

print(transacciones)