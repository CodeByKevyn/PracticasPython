""" Diccionario + condicionales + len():
Crea un diccionario cuenta con "titular", "saldo" (número) y "bloqueada" (True/False).
Imprime "Alerta" si está bloqueada o si su saldo es menor a 50000; de lo contrario imprime "OK". """

cuenta = {
    "titular": "Juan Pérez",
    "saldo": 1500.50,
    "bloqueada": False
}

if cuenta["bloqueada"] or cuenta["saldo"] < 50000:
    print("Alerta")
else:
    print("OK")


""" Función con lista y filtro:
Escribe una función filtrar_altos(valores, limite) que reciba una lista de números y un limite,
y retorne una nueva lista solo con los números mayores o iguales a limite. Pruébala con
[12000, 85000, 45000, 150000] y límite 50000. """

def filtrar_altos(valores, limite):
    lista = []
    for val in valores:
        if val >= limite:
            lista.append(val)
    return lista

print(filtrar_altos([12000, 85000, 45000, 150000], 50000))