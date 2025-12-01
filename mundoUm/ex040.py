#input salário. if >1250 aumento 10%. else 15%
salario = float(input('informe seu salário: R$'))

if salario >= 1250:
    print('seu aumento será de 10%, e seu salário será {:.2f}' .format(salario + (salario * 0.10)))
else:
    print('seu aumento será de 15%, e seu salario será {:.2f}' .format(salario + (salario * 0.15)))