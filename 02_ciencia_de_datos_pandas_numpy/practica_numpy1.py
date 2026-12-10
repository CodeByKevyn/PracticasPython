import numpy as np

""" Radiografía de un arreglo de temperaturas:
Crea un arreglo de NumPy con las temperaturas medidas durante 5 días en Medellín:
[24.5, 26.0, 23.8, 27.2, 25.1].

Imprime su forma (.shape), sus dimensiones (.ndim) y el tipo de dato que guarda (.dtype). """

medellin = np.array([24.5, 26.0, 23.8, 27.2, 25.1])

print(medellin.shape)
print(medellin.ndim)
print(medellin.dtype)

""" Ajuste salarial masivo (Vectorización con un número):
El banco va a aplicar un aumento del 8% (multiplicar por 1.08) a los salarios de 4 analistas junior: 
[2800000, 3100000, 2950000, 3400000].

Guarda esos salarios en un arreglo de NumPy, calcula los nuevos salarios en una sola línea
matemática e imprímelos. """

junior = np.array([2800000, 3100000, 2950000, 3400000])
aumento = junior * 1.08
print(aumento)

""" Cálculo de saldo neto entre dos arreglos:
Tienes los ingresos mensuales de 4 clientes en un arreglo ([4500000, 3200000, 6100000, 2800000])
y sus gastos mensuales en otro arreglo ([3100000, 2900000, 4000000, 3000000]).

Resta ambos arreglos directamente para obtener el ahorro neto de cada cliente en un nuevo arreglo 
e imprímelo (fíjate cómo el último cliente queda en saldo negativo automáticamente). """

ingresos = np.array([4500000, 3200000, 6100000, 2800000])
gastos = np.array ([3100000, 2900000, 4000000, 3000000])

resta = ingresos - gastos
print(resta)