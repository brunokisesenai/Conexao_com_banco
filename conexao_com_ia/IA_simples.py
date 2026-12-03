from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
import numpy as np
import pandas as pd


x_estudos = [[1], [2], [3], [4], [5], [6]]
y_notas = [4.0, 5.6, 7.0, 10, 6.6, 4.5]

modelo_simples = LinearRegression()
modelo_simples.fit(x_estudos, y_notas)

horas_novas = [[12]]
nota_estimada = modelo_simples.predict(horas_novas)

#print("Nota estimada: ", nota_estimada)

#======================================================================================

#GERANDO VALORES

rng = np.random.default_rng(42)
n_linhas = 10_000

horas_estudos = rng.uniform(0.5, 10, size=n_linhas)
print(horas_estudos)








