#5 randint in tupla; print listagens de númeroso gerados menor e maior
from random import randint

lista = (randint(1, 10), randint(1, 10), randint(1, 10), randint(1, 10), randint(1, 10))

print('os números sorteados foram: ', end='')
for n in lista:
    print(f'{n}', end=' ')

print(f'\no maior número sorteado foi: {max(lista)}')
print(f'o menor número sorteado foi: {min(lista)}')