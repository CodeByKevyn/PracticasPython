""" Proyecto Integrador: Motor de Auditoría Bancaria (proyecto_auditoria.py)
Crea un archivo nuevo en Visual Studio Code llamado proyecto_auditoria.py y copia estos datos 
iniciales arriba del todo (simulan lo que llega desde una base de datos del banco):

Python
transacciones_crudas = [
    {"id": "T01", "cliente": "C100", "ciudad": "Medellín", "monto": 450000, "canal": "App"},
    {"id": "T02", "cliente": "C200", "ciudad": "Bogotá", "monto": -15000, "canal": "Web"},
    {"id": "T03", "cliente": "C100", "ciudad": "Medellín", "monto": 1200000, "canal": "App"},
    {"id": "T04", "cliente": "C300", "ciudad": "Cali", "monto": 8500000, "canal": "Sucursal"},
    {"id": "T05", "cliente": "C200", "ciudad": "Bogotá", "monto": 320000, "canal": "Cajero"},
    {"id": "T06", "cliente": "C400", "ciudad": "Barranquilla", "monto": 0, "canal": "App"},
    {"id": "T07", "cliente": "C100", "ciudad": "Envigado", "monto": 950000, "canal": "Web"},
    {"id": "T08", "cliente": "C300", "ciudad": "Cali", "monto": 4100000, "canal": "App"},
    {"id": "T09", "cliente": "C500", "ciudad": "Medellín", "monto": 150000, "canal": "Cajero"},
    {"id": "T10", "cliente": "C100", "ciudad": "Bogotá", "monto": 600000, "canal": "App"}
]

clientes_vip = {"C100", "C300"}
Ahora construye el sistema dividido en 4 funciones (sin usar librerías externas, solo Python puro):

Fase 1: Limpieza de datos (limpiar_transacciones)
Crea una función limpiar_transacciones(registros) que reciba la lista cruda:
Debe recorrer los registros con un ciclo for y descartar cualquier transacción cuyo "monto" sea menor 
o igual a 0 (son errores de captura).
Debe contar cuántos registros corruptos fueron descartados.
Debe retornar una tupla con dos cosas: (lista_limpia, cantidad_descartados).

Fase 2: Analítica de negocio (calcular_metricas)
Crea una función calcular_metricas(registros_limpios) que reciba únicamente las transacciones válidas:
Calcula el monto total transado, el monto promedio y el monto máximo (sin usar max() ni sum(),
 hazlo con ciclo for).
Cuenta cuántas transacciones se hicieron por cada "canal" usando un diccionario de frecuencias.
Encuentra cuántos clientes únicos operaron hoy usando un conjunto (set).
Retorna un diccionario con las claves: "total", "promedio", "maximo", "clientes_unicos" (cantidad) 
y "por_canal" (el diccionario de conteo).

Fase 3: Detector de fraude por ubicuidad (detectar_sospechosos)
Por seguridad, si un mismo cliente realiza transacciones en 3 o más ciudades distintas en el mismo día, 
se marca como alerta de clonación.
Crea una función detectar_sospechosos(registros_limpios) que analice en qué ciudades distintas operó 
cada cliente.(Pista: puedes crear un diccionario donde cada clave sea el ID del cliente y su valor sea 
un conjunto set() con las ciudades donde ha operado, por ejemplo: {"C100": {"Medellín", "Envigado",
 "Bogotá"}}). Retorne una lista con los IDs de los clientes que operaron en 3 o más ciudades distintas.

Fase 4: Orquestador y reporte ejecutivo (Ejecución principal)
Afuera de las funciones, llama a tus tres funciones en orden usando los datos iniciales:
Limpia los datos y desempaqueta la tupla que devuelve la Fase 1.
Calcula las métricas con los datos limpios.
Detecta los clientes sospechosos y usa operaciones de conjuntos (&) contra clientes_vip para 
saber si alguno de los sospechosos es además un cliente VIP.
Imprime un reporte claro y ordenado en la terminal con todos los resultados. """

transacciones_crudas = [
    {"id": "T01", "cliente": "C100", "ciudad": "Medellín", "monto": 450000, "canal": "App"},
    {"id": "T02", "cliente": "C200", "ciudad": "Bogotá", "monto": -15000, "canal": "Web"},
    {"id": "T03", "cliente": "C100", "ciudad": "Medellín", "monto": 1200000, "canal": "App"},
    {"id": "T04", "cliente": "C300", "ciudad": "Cali", "monto": 8500000, "canal": "Sucursal"},
    {"id": "T05", "cliente": "C200", "ciudad": "Bogotá", "monto": 320000, "canal": "Cajero"},
    {"id": "T06", "cliente": "C400", "ciudad": "Barranquilla", "monto": 0, "canal": "App"},
    {"id": "T07", "cliente": "C100", "ciudad": "Envigado", "monto": 950000, "canal": "Web"},
    {"id": "T08", "cliente": "C300", "ciudad": "Cali", "monto": 4100000, "canal": "App"},
    {"id": "T09", "cliente": "C500", "ciudad": "Medellín", "monto": 150000, "canal": "Cajero"},
    {"id": "T10", "cliente": "C100", "ciudad": "Bogotá", "monto": 600000, "canal": "App"}
]

clientes_vip = {"C100", "C300"}

""" Fase 1 """
def limpiar_transacciones(registros):
    cantidad_descartados = 0
    lista_limpia = []
    for registro in registros:
        if registro["monto"] <= 0:
            cantidad_descartados = cantidad_descartados + 1
        elif registro["monto"] > 0:
            lista_limpia.append(registro)

    return (lista_limpia,cantidad_descartados)

""" fase 2 """
def calcular_metricas(registros_limpios):
    total = 0
    contador = 0
    promedio = 0
    maximo = registros_limpios[0]["monto"]
    clientes_unicos = set()
    frecuencias = {}
    
    for registro in registros_limpios:
        if registro["monto"] > 0:
            total = total + registro["monto"]
            contador = contador + 1
            
        if  registro["monto"] > maximo:
            maximo = registro["monto"]

        if registro["canal"] in frecuencias:
            frecuencias[registro["canal"]] = frecuencias[registro["canal"]] + 1
        else:
            frecuencias[registro["canal"]] = 1

        clientes_unicos.add(registro["cliente"])
    promedio = total / contador
    resultados = {
        "total": total,
        "promedio": promedio,
        "maximo": maximo,
        "clientes_unicos": len(clientes_unicos),
        "por_canal": frecuencias
    }
    return resultados
    
"""Fase 3:"""
def detectar_sospechosos(registros_limpios):
    ciudades_cliente = {}

    for registro in registros_limpios:
        cliente = registro["cliente"]
        ciudad = registro["ciudad"]        

        if cliente in ciudades_cliente:
            ciudades_cliente[cliente].add(ciudad)
        else:
            ciudades_cliente[cliente] = {ciudad}

        sospechosos = []

    for cliente in ciudades_cliente:
        if len(ciudades_cliente[cliente]) >= 3:
            sospechosos.append(cliente)

    return sospechosos

""" Fase 4: Orquestador y reporte ejecutivo (Ejecución principal)
Afuera de las funciones, llama a tus tres funciones en orden usando los datos iniciales:
Limpia los datos y desempaqueta la tupla que devuelve la Fase 1.
Calcula las métricas con los datos limpios.
Detecta los clientes sospechosos y usa operaciones de conjuntos (&) contra clientes_vip para 
saber si alguno de los sospechosos es además un cliente VIP.
Imprime un reporte claro y ordenado en la terminal con todos los resultados. """

limpias, descartados = limpiar_transacciones(transacciones_crudas)
metricas = calcular_metricas(limpias)
sospechosos = detectar_sospechosos(limpias)
sospechosos_vip = set(sospechosos) & clientes_vip

print("=== REPORTE EJECUTIVO DE AUDITORÍA ===")
print("Registros descartados:", descartados)
print("Total registros limpios:", len(limpias))
print("Métricas:", metricas)
print("Clientes sospechosos:", sospechosos)
print("Sospechosos VIP:", sospechosos_vip)
print("\n--- Detalle de transacciones limpias ---")
for r in limpias:
    print(r)