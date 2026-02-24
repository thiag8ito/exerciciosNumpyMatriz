#Calcule a matriz inversa da matriz A. Depois, verifique seu trabalho calculando o 
#produto de A pela sua inversa (o resultado deve ser a matriz identidade).

#A matriz inversa de uma matriz quadrada A é outra matriz, chamada A⁻¹, 
#que quando multiplicada por A resulta na matriz identidade 
#(uma matriz que tem 1 na diagonal principal e 0 nos outros elementos). 
#Em outras palavras, A × A⁻¹ = I. A inversa só existe para matrizes quadradas que não sejam 
#singulares, ou seja, que tenham determinante diferente de zero. Ela é usada para resolver sistemas 
# lineares, desfazer transformações e em várias aplicações de álgebra linear.

#O determinante é um número único calculado a partir dos elementos de uma matriz quadrada 
# (mesmo número de linhas e colunas) que resume algumas propriedades fundamentais da matriz.
#Ele indica, por exemplo, se a matriz é invertível (determinante diferente de zero)
#ou singular (determinante igual a zero).

import numpy as np

# Cria a matriz
A = np.array([[4, 7], [2, 6]])
print("Matriz A:")
print(A)

# Calcula a matriz inversa de A
inv_A = np.linalg.inv(A)
print("\nMatriz Inversa de A:")
print(np.round(inv_A, 2))

# Verificando a matriz Identidade

identidade = A @ inv_A
print("\nProduto de A pela sua inversa (deve ser a matriz identidade):")   
print(np.round(identidade, 2))