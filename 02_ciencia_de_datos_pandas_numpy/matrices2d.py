""" Extracción en matriz de sucursales ([fila, columna]):
Tienes los montos transados (en millones) por 3 ciudades (filas: 0 = Medellín, 1 = Bogotá, 2 = Cali)
 durante 3 meses (columnas: 0 = Enero, 1 = Febrero, 2 = Marzo):

Python
transacciones = np.array([
      0e 1f 2m
    [45, 52, 60], fila 0 medellin
    [80, 75, 90], fila 1 bogota
    [30, 35, 42]  fila 2 cali
])
Imprime la forma (.shape) de la matriz.
Extrae e imprime el monto exacto de Cali en Febrero.
Extrae e imprime toda la fila correspondiente a Bogotá.
Extrae e imprime toda la columna correspondiente al mes de Marzo (de las tres ciudades). """

import numpy as np
transacciones = np.array([
    [45, 52, 60],
    [80, 75, 90],
    [30, 35, 42]
])

print(transacciones.shape)
print(transacciones[2, 1])   # 35 (Número exacto: Fila 2, Columna 1)
print(transacciones[1, :])   # [80 75 90] (Fila completa de Bogotá en 1D)
print(transacciones[:, 2])   # [60 90 42] (Columna completa de Marzo en 1D)


""" Limpieza de lecturas de sensor (Filtro booleano compuesto):
Un sensor industrial registró estas temperaturas:
lecturas = np.array([22.5, 23.0, -99.0, 24.1, 22.8, 150.0, 23.4, 22.9])
Los valores -99.0 y 150.0 son fallos de lectura.

Crea un nuevo arreglo llamado lecturas_limpias filtrando únicamente los valores mayores a 0 y 
menores a 100,e imprímelo. """

lecturas = np.array([22.5, 23.0, -99.0, 24.1, 22.8, 150.0, 23.4, 22.9])

lecturas_limpias = lecturas[(lecturas > 0) & (lecturas < 100)]
print(lecturas_limpias)


""" Bono comercial con np.where():
Tienes las ventas mensuales de 5 asesores:
ventas_asesores = np.array([12000000, 8500000, 25000000, 15000000, 9000000])

El banco entrega un bono de $500,000 únicamente a quienes vendan $15,000,000 o más (los demás reciben $0).

Usa np.where() para generar el arreglo bonos, súmalo a ventas_asesores para ver el total generado por
 cada asesor e imprime ambos arreglos. """

ventas_asesores = np.array([12000000, 8500000, 25000000, 15000000, 9000000])

bonos = np.where(ventas_asesores >= 15000000, 500000, 0 )
asesores_bonos = ventas_asesores + bonos

print(bonos)
print(asesores_bonos)

