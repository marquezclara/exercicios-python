#input 4 valores, salvar como tupla. print valores; a) quantas vezes apareceu o valor 9; b) posição em que o primeiro '3' foi digitado; c) quais foram os números pares

lista = (int(input('digite um número: ')),
int(input('digite outro número: ')),
int(input('digite mais um número: ')),
int(input('digite o último número: ')))


print(lista)

#a
print(f'o valor 9 apareceu {lista.count(9)} vezes')

#b
if 3 in lista:
    print(f'o primeiro número 3 apareceu na posição {lista.index(3) + 1}')
else:
    print('o valor 3 não foi digitado')

#c
print(f'os números pares digitados foram: ', end='')
for n in lista:
    if n % 2 == 0:
        print(n, end=' ')