#Resolva o seguinte sistema de equações lineares:

#2x + y = 8
#x + 3y = 7

#Represente o sistema na forma matricial Ax = b e encontre o vetor x (que contém os valores de x e y).

import numpy as np

# Coeficientes das variáveis x e y
A = np.array([[2, 1], [1, 3]])  

# Termos constantes
b = np.array([8, 7])

# Resolvendo o sistema de equações lineares
x = np.linalg.solve(A, b)
print(x)
print("Solução do sistema de equações:")
print(f"x = {x[0]}, y = {x[1]}")