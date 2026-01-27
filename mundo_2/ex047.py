#input idade print se ainda vai alistar, se é a hora ou se já passou
#tempo que falta ou o que passou
from datetime import date

genero = int(input('SELECIONE SEU GÊNERO:\n1 - feminino\n2 - masculino\n: '))

if genero == 1:
    print('você não precisa fazer o alistamento militar obrigatório')
elif genero == 2:
    nasc = int(input('digite o ano em que você nasceu: '))

    atual = date.today().year
    idade = atual - nasc

    if  idade < 18:
        tempoFalta = 18 - idade
        ano = atual + tempoFalta
        print(f'você nasceu em {nasc} e tem {idade} anos\nainda não está na hora de se alistar, faltam {tempoFalta} anos\nseu alistamento será em {ano}')
    elif idade == 18:
        print(f'você nasceu em {nasc} e tem {idade} anos\nestá na hora de se alistar!')
    else:
        tempoPassou = idade - 18
        ano = atual - tempoPassou
        print(f'você nasceu em {nasc} e tem {idade} anos\njá passou da hora de se alistar, você está {tempoPassou} anos atrasado\nseu alistamento foi em {ano}')
else:
    print('opção inválida')