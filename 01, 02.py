#Dado a matriz 4x4 abaixo,
# crie um novo array contendo apenas os elementos da terceira coluna.
import numpy as np

matriz = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
])

# Solução

resultado1 = matriz[:, 2]

print(f"Resultado da terceira coluna:\n {resultado1}\n")

#A partir da mesma matriz do exercício 1, extraia o bloco central 2x2,
# que contém os números 6, 7, 10 e 11.

resultado2 = matriz[1:3, 1:3]

print(f"Resultado do bloco central 2x2:\n {resultado2}")