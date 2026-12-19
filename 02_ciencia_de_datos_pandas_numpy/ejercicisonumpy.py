""" 1. Slicing 2D y copia
Python
import numpy as np

ventas = np.array([
    [100, 120, 130, 140],
    [150, 160, 170, 180],
    [200, 210, 220, 230]
])
Saca las últimas 2 filas y las últimas 2 columnas manteniendo 2D.

Haz una copia con .copy(), cambia el valor [0, 0] de la copia a 999 y comprueba que ventas no cambie. """
import numpy as np

ventas = np.array([
    [100, 120, 130, 140],
    [150, 160, 170, 180],
    [200, 210, 220, 230]
])

print(ventas[1:3,2:4])
copia = ventas[1:3,2:4].copy()

copia[0,0] = 999
print(copia)


""" 2. Filtro booleano compuesto
Python
lecturas = np.array([22.5, 23.0, -99.0, 24.1, 22.8, 150.0, 23.4, 22.9])
Crea lecturas_limpias con valores mayores a 0 y menores a 100 (acuérdate de los paréntesis y &). """

lecturas = np.array([22.5, 23.0, -99.0, 24.1, 22.8, 150.0, 23.4, 22.9])
lecturas_limpias = lecturas[(lecturas > 0) & (lecturas < 100)]
print(lecturas_limpias)

""" 3. np.where() (bonos)
Python
ventas_asesores = np.array([12000000, 8500000, 25000000, 15000000, 9000000])
Calcula bonos: $500,000 si vende >= 15000000, si no 0.

Calcula total = ventas_asesores + bonos e imprime ambos. """
ventas_asesores = np.array([12000000, 8500000, 25000000, 15000000, 9000000])
bonos = np.where(ventas_asesores >= 15000000, 500000, 0)
bonos_asesores = ventas_asesores + bonos
print(bonos_asesores)
""" 4. Estadística rápida
Python
datos = np.array([10, 20, 30, 40, 100])
Imprime mean, median, std, min, max y percentile 75. """

datos = np.array([10, 20, 30, 40, 100])

print(np.mean(datos))
print(np.median(datos))
print(np.std(datos))
print(np.min(datos))
print(np.max(datos))
print(np.percentile(datos, 75))


""" 5. Ejes (axis=0 y axis=1)
Python
trimestres = np.array([
    [1200, 1350, 1100, 1500],  # Medellín
    [2100, 2050, 2300, 2400],  # Bogotá
    [950,  1000, 980,  1150]   # Cali
])
Total por sucursal (3 números).

Promedio por trimestre (4 números). """

trimestres = np.array([
    [1200, 1350, 1100, 1500],  # Medellín
    [2100, 2050, 2300, 2400],  # Bogotá
    [950,  1000, 980,  1150]   # Cali
])

print(np.sum(trimestres, axis = 1))
print(np.mean(trimestres, axis = 0))


""" 6. Normalización Min-Max (datos grandes)
Python
ingresos_grandes = np.array([
    12000000, 18500000, 24000000, 31500000, 42000000,
    55000000, 68000000, 79500000, 91000000, 120000000
])
Aplica (x - min) / (max - min) para dejarlos entre 0 y 1, e imprime el resultado. """

ingresos_grandes = np.array([
    12000000, 18500000, 24000000, 31500000, 42000000,
    55000000, 68000000, 79500000, 91000000, 120000000
])

ingresos_escalados = (ingresos_grandes - np.min(ingresos_grandes)) / (np.max(ingresos_grandes) - np.min(ingresos_grandes))
print(ingresos_escalados)