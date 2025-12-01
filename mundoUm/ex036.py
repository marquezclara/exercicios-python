#input n. par ou ímpar
n = int(input('digite um número: '))
if n % 2 == 0: #se o resto da div do número = 0
    print('esse número é par')
else:
    print('esse número é ímpar')