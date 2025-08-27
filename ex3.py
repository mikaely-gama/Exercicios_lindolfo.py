#Importa a biblioteca
import math

angulo = float(input("Digite um ângulo: "))

angulo_graus = math.radians(angulo)

#Faz a comprimento
seno = math.sin(angulo_graus)
cosseno = math.cos(angulo_graus)
tangente = math.tan(angulo_graus)

#Exibe resultado
print(f"O sena é: {seno:.4f}")
print(f"O cosseno é: {cosseno:.4f}")
print(f"A tangente é: {tangente:.4f}")