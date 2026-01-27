#input 2 valores e mostre menu - 1: somar, 2: mult, 3: maior, 4: novos núm, 5: sair do prog. realizar a operação solicitada
from time import sleep

n1 = int(input('digite o primeiro valor: '))
n2 = int(input('digite o segundo valor: '))
escolha = 0

while escolha != 5:
    print('''=-=-MENU-=-=
[ 1 ] SOMAR
[ 2 ] MULTIPLICAR
[ 3 ] MAIOR NÚMERO
[ 4 ] NOVOS NÚMEROS
[ 5 ] SAIR
=-=DIGITE O NÚMERO=-=''')

    escolha = int(input('informe sua escolha: '))

    if escolha == 1:
        print(f'a soma entre o {n1} e {n2} é {n1 + n2}')
    elif escolha == 2:
        print(f'a multiplicação entre {n1} x {n2} é {n1 * n2}')
    elif escolha == 3:
        if n1 > n2:
            print(f'{n1} é maior que {n2}')
        elif n2 > n1:
            print(f'{n2} é maior que {n1}')
        else:
            print(f'não existe número maior, {n1} é igual a {n2}')
    elif escolha == 4:
        print('informe os valores novamente')
        n1 = int(input('digite o primeiro valor: '))
        n2 = int(input('digite o segundo valor: '))
    elif escolha == 5:
        print('finalizando. . .')
    else:
        escolha = int(input('escolha inválida, tente novamente: '))
    sleep(2)


print('até a próxima')