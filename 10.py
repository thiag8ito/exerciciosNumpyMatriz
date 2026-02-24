#Dada uma matriz 5x5, crie um novo array 1D contendo todos os elementos da borda da matriz, 
#em sentido horário, começando pelo canto superior esquerdo.

import numpy as np

# Cria a matriz
matriz = np.arange(25).reshape(5, 5)
print("Matriz Original:")
print(matriz)

# Extrai os elementos da borda em sentido horário

linha_topo = matriz[0, :]
#print(linha_topo)

borda_direita = matriz[1:, -1]
#print(borda_direita)

linha_inferior = matriz[-1, :-1][::-1]
#print(linha_inferior)

borda_esquerda = matriz[1 :-1, 0][::-1]
print(borda_esquerda)

resultado = np.concatenate((linha_topo, borda_direita, linha_inferior, borda_esquerda))
print("\nArray 1D contendo os elementos da borda em sentido horário:")  
print(resultado)