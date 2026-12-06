""" Tienes una lista de cédulas que se registraron varias veces en un formulario:
cedulas = [1010, 2020, 1010, 3030, 4040, 2020, 1010]
Convierte esa lista en un conjunto (set) para eliminar los duplicados y usa len() para imprimir cuántas
personas únicas se registraron realmente.
Guarda en una tupla llamada resumen el total de registros originales y el total de personas únicas, 
e imprime la tupla. """

cedulas = [1010, 2020, 1010, 3030, 4040, 2020, 1010]
sinduplicados = set(cedulas)

datosoriginales = len(cedulas)
noduplicados = len(sinduplicados)

resumen = (datosoriginales, noduplicados)

print(noduplicados)
print(resumen)

""" Cruce de clientes entre dos productos (Operaciones de set)
El banco quiere lanzar una campaña cruzada. Tienes dos listas con los IDs de clientes que tienen distintos 
productos:
clientes_ahorros = ["C10", "C20", "C30", "C40", "C50", "C20"]
clientes_tarjeta = ["C30", "C50", "C60", "C70", "C30"]
Convierte ambas listas en conjuntos y calcula:
Los clientes que tienen ambos productos al mismo tiempo (intersección).
Los clientes que tienen cuenta de ahorros, pero aún no tienen tarjeta (diferencia) para ofrecerles una.
El total de clientes únicos en todo el banco sumando ambos grupos (unión).
Imprime cada resultado. """

clientes_ahorros = ["C10", "C20", "C30", "C40", "C50", "C20"]
clientes_tarjeta = ["C30", "C50", "C60", "C70", "C30"]

ahorros = set(clientes_ahorros)
tarjeta = set(clientes_tarjeta)

ambos_productos = ahorros & tarjeta
cuenta_no_tarjeta = ahorros - tarjeta 
total = ahorros | tarjeta

print("clientes que tienen ambos productos al mismo tiemp",ambos_productos)
print("Los clientes que tienen cuenta de ahorros, pero aún no tienen tarjeta", cuenta_no_tarjeta)
print("El total de clientes únicos en todo el banco sumando ambos grupos", total)

""" 2. Registro inmutable y desempaquetado (tuple)
Un sistema de monitoreo guarda el resumen diario de un servidor en una tupla con el siguiente orden: 
(fecha, transacciones_exitosas, transacciones_fallidas, tiempo_promedio).
La tupla de hoy es:reporte_dia = ("2026-11-30", 14500, 120, 0.35)
Desempaqueta la tupla en 4 variables independientes con nombres claros.
Calcula el total de transacciones del día (exitosas + fallidas) y el porcentaje de fallos.
Crea una nueva tupla llamada alerta que guarde únicamente la fecha y el porcentaje de fallos, e imprímela. """


reporte_dia = ("2026-11-30", 14500, 120, 0.35)

fecha, transacciones_exitosas, transacciones_fallidas, tiempo_promedio = reporte_dia 

total_transacciones = transacciones_exitosas + transacciones_fallidas
porcentaje_fallos = (transacciones_fallidas / total_transacciones) * 100

alerta = (fecha, porcentaje_fallos)

print(alerta)

""" 3. Detector de fraude por cambio de ciudad (set + len)
Por seguridad, si una tarjeta de crédito se usa en 3 o más ciudades distintas en un mismo día, se considera
un patrón sospechoso de clonación.
Tienes el historial de ciudades donde se registró actividad hoy para una tarjeta:
ciudades_uso = ["Medellín", "Medellín", "Envigado", "Bogotá", "Medellín", "Cali"]

Usa un conjunto para determinar cuántas ciudades diferentes registró la tarjeta y evalúa con un 
condicional si se debe bloquear por sospecha de clonación (>= 3 ciudades distintas) o si la actividad es 
normal. """

ciudades_uso = ["Medellín", "Medellín", "Envigado", "Bogotá", "Medellín", "Cali"]
ciudades_diferente = set(ciudades_uso)
conteo = len(ciudades_diferente)

if conteo >= 3:
    print("actividad sospechosa")
else:
    print("Actividad normal")



""" 4. Auditoría de listas de diccionarios (Integrando todo)
Recibes los registros de acceso a una plataforma interna durante la mañana:

Python
accesos = [
    {"usuario": "ana.p", "modulo": "Creditos"},
    {"usuario": "juan.m", "modulo": "Ahorros"},
    {"usuario": "ana.p", "modulo": "Ahorros"},
    {"usuario": "luis.r", "modulo": "Creditos"},
    {"usuario": "juan.m", "modulo": "Ahorros"}
]
Recorre la lista con un ciclo for para extraer todos los nombres de usuario en una lista,
 luego convierte esa lista a un conjunto para obtener los usuarios únicos que ingresaron hoy,
e imprime cuántos fueron y quiénes son. """

accesos = [
    {"usuario": "ana.p", "modulo": "Creditos"},
    {"usuario": "juan.m", "modulo": "Ahorros"},
    {"usuario": "ana.p", "modulo": "Ahorros"},
    {"usuario": "luis.r", "modulo": "Creditos"},
    {"usuario": "juan.m", "modulo": "Ahorros"}
]

usuarios = []

for acceso in accesos:
     usuarios.append(acceso["usuario"])
     
usuarios_unicos = set(usuarios)
print("Total únicos:", len(usuarios_unicos))
print("Quiénes son:", usuarios_unicos)
print(usuarios)