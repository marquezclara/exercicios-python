#input nascimento print categoria de acordo c a idade
#<=9 = mirim, <=14 = infantil, <=19 = junior, <=25 = sênior, > = master
from datetime import date

nasc = int(input('em que ano você nasceu? '))

idade = date.today().year - nasc 

if idade <= 9:
    print(f'você nasceu em {nasc}, tem {idade} anos e sua categoria é MIRIM')
elif idade <= 14:
    print(f'você nasceu em {nasc}, tem {idade} anos e sua categoria é INFANTIL')
elif idade <= 19:
    print(f'você nasceu em {nasc}, tem {idade} anos e sua categoria é JUNIOR')
elif idade <= 25:
    print(f'você nasceu em {nasc}, tem {idade} anos e dua categoria é SÊNIOR')
else:
    print(f'você nasceu em {nasc}, tem {idade} anos e sua categoria é MASTER')