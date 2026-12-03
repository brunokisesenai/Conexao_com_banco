from sklearn.linear_model import LinearRegression

x_estudos = [[1], [2], [3], [4], [5], [6]]
y_notas = [4.0, 5.6, 7.0, 10, 6.6, 4.5]

modelo_simples = LinearRegression()
modelo_simples.fit(x_estudos, y_notas)

horas_novas = [[12]]
nota_estimada = modelo_simples.predict(horas_novas)

print("Nota estimada: ", nota_estimada)