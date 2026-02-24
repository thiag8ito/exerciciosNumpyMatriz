#Dada a matriz abaixo (preenchida com zeros)
#adicione o valor 5 apenas ao bloco central 2x2.

import numpy as np

matriz = np.zeros((4, 4), dtype = int)
print("Matriz Original:")
print(matriz)

matriz[1:3, 1:3] = 5
print("\nMatriz com bloco central 2x2 preenchido com 5:")
print(matriz)
