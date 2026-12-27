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


print(df.shape)
print(df.head(2))
df.info()
print(df.describe())

serie = df["ciudad"]

print(serie)