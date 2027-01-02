import pandas as pd

datos_sucursales = {
    "ingresos": [18500000, 9200000, 24800000, 6400000, 15100000],
    "unidades": [310, 145, 420, 98, 260],
    "estado": ["activa", "activa", "activa", "revision", "activa"],
}

sucursales = ["Centro", "Poblado", "Norte", "Occidente", "Envigado"]
df = pd.DataFrame(datos_sucursales, index=sucursales)
print(df)

""" Diagnóstico de salud del archivo: revisa dimensiones, estructura general y resumen estadístico 
para detectar a simple vista si hay tipos raros, escalas engañosas o valores extremos. """
print(df.shape)
print("------")
df.info()
print("------")
print(df.describe)
print("------")
print(df.head())


""" Auditoría puntual por etiqueta (.loc):

Revisa el expediente completo de una sucursal específica por su nombre.

Extrae un dato puntual cruzando sucursal y campo para verificar un reporte verbal.

Toma un tramo inclusivo de sucursales y compáralo solo en dos métricas clave.

Aísla una columna completa por nombre para comprobar su coherencia. """

