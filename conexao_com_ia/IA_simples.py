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

horas_estudos = rng.uniform(2, 10, size=n_linhas)
ruido = rng.normal(0.0, 2.0, size=n_linhas)

notas = np.clip(horas_estudos + ruido, a_min=0.0, a_max=10.0)

df_notas = pd.DataFrame(
    {
        "horas_estudos": horas_estudos,
        "nota_final": notas,
    }
)

#print(df_notas)
#print(df_notas.info())

#x_estudos = df_notas["horas_estudos"]
#y_notas = df_notas["nota_final"]

# armazena os dados do DataFrame como material para a IA
#modelo_complexo = LinearRegression()
#modelo_complexo.fit(x_estudos, y_notas)

#df_notas["modelo_complexo"] = 10
#estimativa = modelo_complexo.predict([[10]])

#print("Estimativa para o aluno que tiver 10 horas de estudo:", estimativa[0])

x_estudos = df_notas[["horas_estudos"]]
y_notas = df_notas["nota_final"]

# Cria e treina o modelo
modelo_complexo = LinearRegression()
modelo_complexo.fit(x_estudos, y_notas)
previsoes = modelo_complexo.predict(x_estudos)
mae = mean_absolute_error(y_notas, previsoes)

# Faz a previsão para um aluno que estudou 10 horas
estimativa_horas = 10.47
estimativa = modelo_complexo.predict([[estimativa_horas]])[0]

print(f"Estimativa para o aluno que tiver {estimativa_horas} horas de estudo: "
      f"{np.clip(estimativa, a_min=0.0, a_max=10.0):.2f}")
print(f"Coeficiente angular (ganho médio por hora): {modelo_complexo.coef_[0]:.2f}")
print(f"Erro médio absoluto: {mae:.2f}")



