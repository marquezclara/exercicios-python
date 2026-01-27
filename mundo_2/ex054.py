#laços de repetição, iterações com FOR
for c in range(0, 6): #laço simples
    print('oi')
print('fim')

for c in range(1, 7): #laço simples a partir do 1
    print(c)
print('fim')

for c in range(1, 7, 2): #laço com salto
    print(c)
print('fim')

for c in range(6, 0, -1): #laço decrescente *terceiro elemento = "salto"
    print(c)
print('fim')

#--------------------------

#laço com início/fim/salto determinados pelo usuário
i = int(input('início: '))
f = int(input('fim: '))
p = int(input('passo: '))
for c in range(i, f+1, p):
    print(c)
print('fim')

#laço input
for c in range(0, 10):
    n = int(input('digite um valor: '))
print('fim')

#somatório usando laço for
s = 0
for c in range(0, 3):
    n = int(input('digite um número: '))
    s = s + n #s += n
print(f'o somatório de todos os valores foi {s}')