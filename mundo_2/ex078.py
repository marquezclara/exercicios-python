#tabuada c/ números inteiros para cada valor digitado. break quando o número solicitado for negativo
cont = 1
while True:
    print('-=-' * 5)
    print('TABUADA MASTER')
    print('-=-' * 5)

    n = int(input('digite um número para descobrir sua tabuada: '))

    if n >= 0:
        for cont in range (1,11):
            print(f'{n} x {cont} = {n * cont}')
            cont = cont + 1
    else:
        break

print('obrigado por utilizar a TABUADA MASTER')