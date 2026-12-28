import pandas as pd

cartera = [
    {"id": "K01", "segmento": "Pyme",        "ciudad": "Medellín", "saldo": 15000000},
    {"id": "K02", "segmento": "Personas",    "ciudad": "Bogotá",   "saldo": 2500000},
    {"id": "K03", "segmento": "Pyme",        "ciudad": "Cali",     "saldo": 4200000},
    {"id": "K04", "segmento": "Personas",    "ciudad": "Medellín", "saldo": 8200000},
    {"id": "K05", "segmento": "Empresarial", "ciudad": "Bogotá",   "saldo": 45000000},
    {"id": "K06", "segmento": "Personas",    "ciudad": "Cali",     "saldo": 1800000},
]

df = pd.DataFrame(cartera)

""" Nivel 1: Reflejo básico (sin pensar)
Imprime solo el tamaño de la tabla en formato (filas, columnas).

Muestra únicamente los 2 primeros registros.

Saca la columna segmento en una variable seg e imprímela. """

print(df.shape)
print("--------")
print(df.head(2))
print("--------")
seg = df["segmento"]
print(seg)
print("--------")

""" Nivel 2: Leer la radiografía
Ejecuta la radiografía de tipos y nulos (recuerda: sin print() envolviéndola).

Saca el resumen estadístico de las columnas numéricas.

En un comentario arriba de tu código, anota qué columna aparece en describe() y por qué no salen id,
 segmento ni ciudad. """

df.info()
print("--------")
print(df.describe())
print("--------")
""" en describe sale el conteo de cuantos datos hay el promedio las desviaciones estandar 
el min el 25% el 50% que seria la mediana el 75% de los percentiles y el valor max 
y no salen las otras tablas porque describe solo mira que columna es de numeros y ya lo ejecuta y saca todo  """

""" Nivel 3: Predice antes de correr (ojo clínico)
Antes de ejecutar, escribe en un comentario qué esperas ver:
7. df.head() (sin número adentro).
8. type(df["saldo"]) vs type(df[["saldo"]]).
9. df["saldo"].shape (¿cuántos números salen aquí y por qué?). """

""" 7R// pues siempre es 5 si esta vacio como valor por defecto
8R// en el type(df["saldo"]) me esperaria ver el tipo de dato bueno no se supongo lo unico que se 
esque uno es una serie y el otro el dataframe 
9R// saldria (6,1) ya que solo estamos en la columna saldo y es de una dimension 
 """
print(df.head())
print("--------")
print(type(df["saldo"]))
print("--------")
print(type(df[["saldo"]]))
print("--------")
print(df["saldo"].shape)
print("--------")

""" Usa shape, info() y describe() sobre df_sucio y responde en comentarios:

¿Qué pasó con la fila K02 en ciudad?
pues no existe directamente esque ala vez no se leer mucho la consola pues no se ahroa 
me explicas bien que puedo observar
¿Por qué saldo no aparece en describe()?
saldo no sale porque en K02 esta saldo en parentesis osea cuenta como texto string entonces describe no saca ningun promedio ni std ni nada
¿Qué columna tiene menos non-null?
segmento y ciudad son los que tienen menos non-null """

cartera_sucia = [
    {"id": "K01", "segmento": "Pyme",     "ciudad": "Medellín", "saldo": 15000000},
    {"id": "K02", "segmento": "Personas", "saldo": "2500000"},
    {"id": "K03", "ciudad": "Cali",     "saldo": 4200000},
]
df_sucio = pd.DataFrame(cartera_sucia)

print(df_sucio.shape)
print("--------")
df_sucio.info()
print("--------")
print(df_sucio.describe())











""" Borra o tapa tu bloque anterior y, de memoria, escribe las 4 
líneas de exploración en el orden que tú prefieras + extrae df["ciudad"].

Si alguien te pregunta: "¿cuál es la diferencia entre df.shape y df.head(3)?",
respóndelo en 1 línea usando la palabra atributo o método. 
la diferencia es que shape te da la cantidad de filas y columnas y df.head te da las columnas con sus filas
"""
print("--------")
print(df_sucio.shape)
print("--------")
df_sucio.info()
print("--------")
print(df_sucio.describe())
print("--------")
print(df_sucio.head())
print("--------")
ciudad = df_sucio["ciudad"]
print("--------")
print(ciudad)