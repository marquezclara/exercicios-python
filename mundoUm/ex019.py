#input ler número real e print com a sua porção inteira
from math import trunc

n = float(input('digite um número real: '))
i = int(n)

print(f'a porção inteira do número {n} é {i}')
print('a porção inteira do múmero {} é {}' .format(n, trunc(n)))