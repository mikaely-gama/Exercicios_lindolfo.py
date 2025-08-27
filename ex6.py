#Importa a biblioteca
import random

#Declara os numero
numeros = random.sample(range(1, 60), 6)

#Deixa os números em ordem.
numeros.sort()

#Exibe resultado
print("Números sorteados:", numeros)