""" 1.1 Radiografía de un arreglo
Crea un arreglo tiempos_ms con 12 valores de latencia usando np.linspace entre 15 y 120. 
Imprime su shape, ndim, size y dtype. """

import numpy as np

tiempos_ms = np.linspace(15, 120, 12)

print(tiempos_ms.ndim)
print(tiempos_ms.size)
print(tiempos_ms.dtype)

""" 
1.2 Plantillas de arranque
Genera:

Una matriz de ceros stock_inicial de (4, 6) con tipo int32.

Un arreglo pesos de 5 elementos en 1.0 usando np.ones.

Un arreglo ids_lote del 100 al 145 saltando de 5 en 5 con np.arange. """


stock_inicial = np.zeros((4, 6), dtype=np.int32)
pesos = np.ones(5)
ids_lote = np.arange(100,145,5)
print(ids_lote)


""" Bloque 2: Vectorización y broadcasting
2.1 Ajuste de precios por inflación
Tienes precios = np.array([18500, 42000, 9900, 125000, 64300]). Aplica un incremento del 7.5% 
en una sola línea y redondea a enteros. """

precios = np.array([18500, 42000, 9900, 125000, 64300])

incremento = precios * 1.075
print(np.round(incremento))

""" 2.2 Recargo por distancia (broadcasting 2D + 1D)
Tienes tarifas_base de forma (3, 4) (3 rutas × 4 franjas) y recargo_franja = 
np.array([500, 1200, 2000, 800]). Súmalos sin bucles y verifica que el resultado conserve (3, 4). """

tarifas_base = np.full((3, 4), 10000)
recargo_franja = np.array([500, 1200, 2000, 800])
suma = tarifas_base + recargo_franja
print(suma.shape)


""" 3.1 Recorte quirúrgico sin aplastar 2D
Dada una matriz ventas_sem de forma (5, 7) (5 semanas × 7 días):

Extrae las últimas 2 semanas y los días de fin de semana (últimas 2 columnas) conservando 2D.

Extrae toda la columna del miércoles (índice 2) en formato 1D.

Haz una copia aislada (sub = ...copy()) y modifica una celda sin tocar la original """

ventas_sem = np.full((5, 7), 100)

""" 
3.2 Filtro compuesto con paréntesis
Tienes consumo_kwh = np.array([140, -5, 320, 0, 890, 15000, 210, 405, -1, 612]). Filtra 
los consumos válidos: mayores a 0 y menores o iguales a 1200. """



""" 3.3 Semáforo de alertas con np.where
Sobre consumo_kwh, crea estado_medidor: "CRITICO" si es > 1000 o < 0, y "NORMAL" en el resto. """



""" 3.4 Escalonado con np.select (tipo if / elif / else)
Clasifica tiempos_ms (o un arreglo de latencias) en tres niveles: 

< 30 → "Rapido"

30 a 80 (inclusive) → "Aceptable"

> 80 → "Lento" """


""" Bloque 4: Estadística, ejes (axis) y Min-Max con datos grandes
4.1 Auditoría de telemetría (10.000 registros)
Genera un arreglo grande con semilla reproducible:

Python
rng = np.random.default_rng(42)
latencias = rng.normal(loc=85.0, scale=22.0, size=10_000)
# Inyecta 15 picos extremos al final para simular fallos de red
latencias[-15:] = 950.0
Calcula e imprime: mean, median, std, min, max, percentil 25, 75 y 95. Explica en un comentario 
por qué mean se dispara frente a median. """



""" 4.2 Matriz operativa por ejes
Crea operacion = rng.integers(50, 500, size=(24, 6)) (24 horas × 6 líneas de producción):

Total por línea de producción (6 valores).

Promedio por hora del día (24 valores).

Máximo global y en qué posición (fila, col) ocurre (pista: np.unravel_index(np.argmax(...),
 operacion.shape)). """

""" 4.3 Normalización Min-Max a escala grande (recaudo / transacciones)
Simula un dataset grande de montos:

Python
rng = np.random.default_rng(2026)
montos = rng.integers(10_000, 50_000_000, size=50_000).astype(np.float64)
Aplica la fórmula Min-Max para obtener montos_norm en [0, 1].

Verifica con assert (o print) que min sea ~0.0 y max sea ~1.0.

Caso trampa (constante): crea constante = np.full(10_000, 3_500_000.0) y prueba qué pasa si aplicas Min-Max a ciegas; luego protégelo con una validación para que devuelva ceros en vez de NaN.

4.4 Normalización Min-Max por columna (estilo tabla)
Crea metricas = rng.uniform(low=[100, 0, 5], high=[900, 1, 120], size=(4_000, 3)). 
Normaliza cada columna por separado a [0, 1] usando axis=0 y keepdims=True (o min/max por columna). """