#ler num int. print num primo ou não
print('-=-' * 10)
print('VERIFICADOR DE NÚMERO PRIMO')
print('-=-' * 10)

n = int(input('digite um número para verificar: '))
total = 0
for i in range(1, n + 1):
    if n % i == 0:
        print('\033[34m', end=' ') #i múltiplos de n
        total += 1
    else:
        print('\033[31m', end=' ') #i que não são

    print(i, end=' ')
print(f'\n\033[mo número foi divisível {total} vezes')

if total == 2:
    print('e por isso ele É primo')

else:
    print('e por isso ele NÃO é primo')