#Dada a matriz abaixo, crie uma nova matriz onde todos os números maiores que 8 sejam
#substituídos pelo valor -1. Crie uma cópia da matriz antes de fazer a operação.

import numpy as np

# Cria a matriz
dados = np.arange(16).reshape(4, 4)
print("Matriz Original:")
print(dados)

# Cria uma cópia da matriz
copia_dados = np.copy(dados)
print("\nCópia da Matriz Original:")
print(copia_dados)

# Substitui os valores maiores que 8 por -1
copia_dados[copia_dados > 8] = -1
print("\nCópia da Matriz Original com valores maiores que 8 substituídos por -1:")
print(copia_dados)