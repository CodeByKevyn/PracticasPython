import pandas as pd

cartera = [
    {"id": "K01", "segmento": "Pyme", "ciudad": "Medellín", "saldo": 15000000},
    {"id": "K02", "segmento": "Personas", "ciudad": "Bogotá", "saldo": 2500000},
    {"id": "K03", "segmento": "Pyme", "ciudad": "Cali", "saldo": 4200000},
    {"id": "K04", "segmento": "Personas", "ciudad": "Medellín", "saldo": 8200000},
    {"id": "K05", "segmento": "Empresarial", "ciudad": "Bogotá", "saldo": 45000000},
    {"id": "K06", "segmento": "Personas", "ciudad": "Cali", "saldo": 1800000}
]

df = pd.DataFrame(cartera)


""" Con .loc: Imprime la "ciudad" y el "saldo" del cliente en la fila 4 (K05).

Con .iloc: Imprime las primeras 3 filas (índice 0:3) y todas las columnas (:).

Filtro múltiple: Crea un DataFrame llamado filtro con los clientes cuyo "segmento" sea "Personas" 
y su "saldo" sea mayor a 2000000. Imprímelo.

Nueva columna: Agrega a df una columna llamada "impuesto_4x1000" que sea el saldo multiplicado por 0.004.
Imprime df. """

print(df)
print("-----")
print(df.loc[4, ["ciudad","saldo"]])
print("-----")
print(df.iloc[0:3, :])
print("-----")
filtro = df[(df["segmento"] == "Personas") & (df["saldo"] > 2000000)]
print(filtro)
print("-----")
df["impuesto_4x1000"] = df["saldo"] * 0.004
print(df)