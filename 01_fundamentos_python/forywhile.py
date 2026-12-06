""" Imagina que tienes una lista de tiempos de respuesta en segundos: 
tiempos = [0.4, 1.2, 0.8, 5.5, 0.3, 0.9]. Si quieres sumar los tiempos menores a 2.0 segundos,
ignorar valores negativos si existieran y detenerte si encuentras un pico mayor o igual a 5.0 segundos """

tiempos = [0.4, 1.2, 0.8, 5.5, 0.3, 0.9]
suma = 0

for tiempo in tiempos:
    if tiempo < 0:
        continue
    elif tiempo > 5.0:
        break
    elif tiempo < 2.0:
        suma = suma + tiempo
    

print(suma)