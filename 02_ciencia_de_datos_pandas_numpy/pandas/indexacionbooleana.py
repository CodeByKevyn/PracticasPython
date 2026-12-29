import pandas as pd
paises = [
    {"pais": "China",      "continente": "Asia",    "poblacion_millones": 1409},
    {"pais": "India",      "continente": "Asia",    "poblacion_millones": 1450},
    {"pais": "EE. UU.",    "continente": "América", "poblacion_millones": 345},
    {"pais": "Brasil",     "continente": "América", "poblacion_millones": 212},
    {"pais": "Colombia",   "continente": "América", "poblacion_millones": 52},
    {"pais": "Alemania",   "continente": "Europa",  "poblacion_millones": 84},
    {"pais": "Egipto",     "continente": "África",  "poblacion_millones": 114},
    {"pais": "Vietnam",    "continente": "Asia",    "poblacion_millones": 100},
]


""" Usa el mismo df de países de arriba y resuelve estos retos en tu archivo de práctica:

Nivel 1: Condición directa
Filtra los países con más de 80 millones de habitantes y guárdalos en df_80m.

Muestra solo los nombres de esos países (df_80m["pais"]) y revisa cuántos son con .shape. """

df = pd.DataFrame(paises)

df_80m = df[df["poblacion_millones"] > 80]
print(df_80m)

print(df_80m["pais"])
print(df_80m["pais"].shape)

""" Nivel 2: Mirar la máscara antes de filtrar
Guarda en es_asia = df["continente"] == "Asia" e imprímela para confirmar qué tipo de objeto es
(type(es_asia)).

Usa es_asia para filtrar df y sacar el promedio de población de Asia. """
print("---------")
es_asia = df["continente"] == "Asia"
print(type(es_asia))
print(es_asia)

""" es decir aqui aplicamos la mascara osea el filtro directo a df y se lo asignamos a df_asia """
df_asia = df[es_asia]
print(df_asia)
promedio = df_asia["poblacion_millones"].mean()
print("Promedio del continente de asia: ", promedio)



""" continente de america """

""" Nivel 2: Mirar la máscara antes de filtrar
Guarda en es_america = df["continente"] == "América" e imprímela para confirmar qué tipo de objeto es
(type(es_asia)).

Usa es_america para filtrar df y sacar el promedio de población de América. """
print("---------")
es_america = df["continente"] == "América"
print(es_america)
df_america = df[es_america]
print(df_america)
promedio = df_america["poblacion_millones"].mean()
print(promedio)


""" Nivel 3: Dos condiciones (& y |)
Obtén los países de América con más de 80 millones de habitantes.

Obtén los países que sean de Europa o tengan menos de 80 millones de habitantes. """
print("------")
df_aamerica = df[(df["continente"] == "América") & (df["poblacion_millones"] > 80)]
print(df_aamerica)
print("------")
df_europa = df[(df["continente"] == "Europa") | (df["poblacion_millones"] < 80)]
print(df_europa)


""" Nivel 4: Negación y selección de columnas
Usa ~ para obtener los países que NO superan los 80 millones de habitantes.

Filtra los países de más de 80 millones, pero quédate solo con las columnas 
["pais", "poblacion_millones"]. """
print("----")
df_negacion = df[~(df["poblacion_millones"] > 80)]
print(df_negacion)

print("----")
df_mas80 = df[(df["poblacion_millones"] > 80)]
print(df_mas80[["pais", "poblacion_millones"]])

""" Nivel 5: Mini-trampa de ojo clínico
Antes de correr, predice qué pasa si escribes df["poblacion_millones"] > 80 & df["continente"] == "Asia"
sin paréntesis (pista: precedencia de operadores en Python).

segun yo faltan los parentesis siempre dices que las condiciones van entre parentesis ya que el
& dice que se tienen que cumplir los dos que poblacion mayor de 80m y sea continente asia ahh y que 
la mascara no se esta aplicando directamente al poner solo lso parentesis me va a salir solo true o false
no los paises con la poblacion que cumplan la condicion"""

df_prueba = df[(df["poblacion_millones"] > 80) & (df["continente"] == "Asia")] 
print(df_prueba)

print("---")
import pandas as pd

