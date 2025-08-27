 #Importa a biblioteca
import random

#Declare os nomes
nome_1 = input("Digite um nome: ")
nome_2 = input("Digite um nome: ")
nome_3 = input("Digite um nome: ")
nome_4 = input("Digite um nome: ")

#Lista de nomes
lista = [nome_1, nome_2, nome_3, nome_4]

#Faz o processo de embaralhamento
embaralhamento = random.shuffle(lista)

#exibe o resultado
print(f"A ordem é: {lista}")
