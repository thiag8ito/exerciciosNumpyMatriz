#Dadas as duas matrizes A e B abaixo, calcule o produto matricial entre A e B.

import numpy as np

A = np.array([[1, 2, 3],
              [4, 5, 6]])
B= np.array([[7, 8],
             [9, 10],
             [11, 12]])

produto = A @ B

print(f"Produto matricial entre A e B:\n {produto}")