#Dada a matriz 9x9 abaixo, crie um novo array que contenha apenas os valores
#das linhas de índice par e as colunas de índice ímpar.

import numpy as np

matriz = np.arange(81).reshape(9, 9)

print("Matriz Original:")
print(matriz)

resultado = matriz[::2, 1::2]

print("\nLinhas pares e colunas impares:")
print(resultado)