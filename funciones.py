""" Función de evaluación de riesgo crediticio:
Crea una función llamada evaluar_cliente que reciba dos parámetros: ingresos y tiene_mora (booleano).

Si tiene mora, la función debe retornar "Rechazado".

Si no tiene mora y sus ingresos son de $2,500,000 o más, debe retornar "Aprobado".

En cualquier otro caso, debe retornar "En estudio".
(Afuera de la función, llámala tres veces con distintos clientes e imprime cada resultado). """

def evaluar_cliente(ingresos, tiene_mora):
    if tiene_mora:
        return "Rechazado"
    elif ingresos > 2500000:
        return "Aprobado"
    else:
        return "En estudio"

cliente1 = evaluar_cliente(2800000, False)
cliente2 = evaluar_cliente(1800000, True)
cliente3 = evaluar_cliente(800000, False)

print(cliente1)
print(cliente2)
print(cliente3)


""" Función estadística de desviación respecto a la media:
Crea una función llamada limpiar_y_promediar que reciba una lista de números datos.

La función debe ignorar cualquier número negativo o igual a cero (<= 0).

Con los datos válidos restantes, debe calcular y retornar su promedio.

Si la lista no tiene ningún dato válido (para evitar dividir entre cero), debe retornar 0.
(Pruébala afuera con [10, -5, 20, 0, 30] y luego con [-1, -8, 0]). """


def limpiar_y_promediar(lista):
    suma = 0
    cantidad = 0
    promedio = 0
    for dato in lista:
        if dato <= 0:
            continue
        elif dato > 0:
            cantidad = cantidad + 1
            suma = suma + dato
    if cantidad == 0:
        return 0
            
    promedio = suma / cantidad
    return promedio

prueba = limpiar_y_promediar([10, -5, 20, 0, 30])
print(prueba)
            



""" Función clasificadora de transacciones (Combinando listas, diccionarios y def):
Crea una función llamada resumen_transacciones que reciba una lista de montos movimientos.

Debe recorrer la lista y retornar un diccionario con dos claves: "total_aprobado" 
(la suma de todos los montos mayores a 0 y menores o iguales a $5,000,000) y "alertas_fraude" 
(la cantidad de movimientos que superan $5,000,000).
(Pruébala afuera con [200000, 7500000, 1200000, -50, 9000000, 800000]).
 """

def resumen_transacciones(listaa):
    suma = 0
    cantidad = 0
    diccionario = {"total_aprobado" : 0, "alertas_fraude" : 0}
    for datos in listaa:
        if datos > 0 and datos <= 5000000:
            suma = suma + datos
        if datos > 5000000:
            cantidad = cantidad + 1
    diccionario["total_aprobado"] = suma
    diccionario["alertas_fraude"] = cantidad
    return diccionario

print(resumen_transacciones([200000, 7500000, 1200000, -50, 9000000, 800000]))



