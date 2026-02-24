#Normalize a matriz abaixo. 

#A normalização (Z-score) é feita subtraindo a média de todos os elementos
#de cada elemento e, em seguida, dividindo pelo desvio padrão. 

#Fórmula: (X - media) / desvio_padrao.

import numpy as np

# Cria a matriz
matriz = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])

media = np.mean(matriz)
print(f"Média: {media}")

desvio_padrao = np.std(matriz)
print(f"Desvio Padrão: {desvio_padrao}")

normalizada = (matriz - media) / desvio_padrao
print("\nMatriz Normalizada:")
print(normalizada)