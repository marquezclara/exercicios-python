#input cateto oposto / adj. print hipotenusa
from math import hypot

apo = float(input('digite o valor do cateto oposto: '))
adj = float(input('digite o valor do cateto adjacente: '))

hip = hypot(apo, adj)

print(f'o valor da hipotenusa é de {hip :.2f}')