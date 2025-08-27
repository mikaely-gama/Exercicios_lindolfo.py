
#Importa a biblioteca
import math

#Declara a variavel os catetos
cto_op = float(input("Digite o valor do cateto oposto: "))

cta_ad = float(input("Digite o valor do cateto adjacente:")) 

#Faz a soma dos catetos
hipotenusa = math.sqrt(cto_op**2+cta_ad**2)

#Exibe resultado
print(f"O valor da hipotenusa é igual a: {hipotenusa}")