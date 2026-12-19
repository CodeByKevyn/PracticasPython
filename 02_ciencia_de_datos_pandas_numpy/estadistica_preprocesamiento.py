""" Métricas de dispersión sobre datos limpios:
Toma el mismo arreglo limpio del ejercicio anterior:
lecturas_limpias = np.array([22.5, 23.0, 24.1, 22.8, 23.4, 22.9])

Calcula e imprime la media (np.mean), la mediana (np.median) y la desviación estándar (np.std). """

import numpy as np
lecturas_limpias = np.array([22.5, 23.0, 24.1, 22.8, 23.4, 22.9])

print(np.mean(lecturas_limpias))
print(np.median(lecturas_limpias))
print(np.std(lecturas_limpias))


""" Totales por sucursal y por trimestre (axis=0 y axis=1):
Una matriz guarda las transacciones aprobadas en 3 sucursales (filas: Medellín, Bogotá, Cali)
durante 4 trimestres (columnas: Q1, Q2, Q3, Q4):

Python
trimestres = np.array([
    [1200, 1350, 1100, 1500],  # Medellín
    [2100, 2050, 2300, 2400],  # Bogotá
    [950,  1000, 980,  1150]   # Cali
])
Calcula e imprime el total anual de transacciones de cada sucursal usando np.sum()
con el axis correcto (debe darte 3 números).

Calcula e imprime el total de transacciones de cada trimestre sumando las tres
ciudades usando np.sum() con el axis correcto (debe darte 4 números). """

trimestres = np.array([
    [1200, 1350, 1100, 1500],  # Medellín
    [2100, 2050, 2300, 2400],  # Bogotá
    [950,  1000, 980,  1150]   # Cali
])


print(np.sum(trimestres, axis = 1))
print(np.sum(trimestres, axis = 0))


""" Escalado Min-Max de ingresos:
Dado el arreglo ingresos = np.array([1500000, 3000000, 4500000, 6000000, 7500000]):

Aplica la fórmula de normalización Min-Max usando np.min() y np.max() para obtener 
ingresos_escalados e imprímelo (debe darte [0.   0.25 0.5  0.75 1.  ]). """

ingresos = np.array([1500000, 3000000, 4500000, 6000000, 7500000])

ingresos_escalados = (ingresos - np.min(ingresos)) / (np.max(ingresos) - np.min(ingresos))
print(ingresos_escalados)