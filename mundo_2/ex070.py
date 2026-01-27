#input núm e mostre o seu fatorial - while e for
n = int(input('digite um número: '))
c = n
f = 1

print(f'calculando {n}!. . .')
while c > 0:
    print(f'{c}', end='')
    print(' x ' if c > 1 else ' = ', end='')
    f *= c
    c -= 1

print(f'{f}')
