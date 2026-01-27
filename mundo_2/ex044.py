#prog aprovar empréstimo bancário. input valorCasa, salário e em qts anos será quitado.
#calcular valor prestação, se prestação >30%salário = negado. se < = valor da prestação
from time import sleep

casa = float(input('informe o valor da casa: r$'))
salario = float(input('agora informe o seu salário: R$'))
anos = int(input('em quantos anos pretende quitar o empréstimo? '))

prestacao = casa / (anos * 12)

print('analisando crédito. . .')
sleep(3)

if prestacao < (salario * 0.30):
    print('empréstimo aprovado! as parcelas de sua prestação serão de {:.2f} a serem pagas em {} anos' .format(prestacao, anos))
else:
    print(f'empréstimo NEGADO. a parcela de {prestacao:.2f} é superior a 30% do seu salário')