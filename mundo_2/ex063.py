#ler ano nasc de 7 pessoas. print quantas não atingiram a maioridade e quantas já são maiores
from datetime import date

maiores = 0
menores = 0
for i in range(1, 8):
    nasc = int(input('informe o {}º ano de nascimento: ' .format(i)))
    idade = date.today().year - nasc
    if idade >= 18:
        maiores = maiores + 1
    else:
        menores = menores + 1

print(f'{menores} pessoas são menores de idade, e {maiores} são maiores de idade')
