#input 2 números int e comparar, msg na tela: o primeiro/segundo é maior - não existe valor maior, são iguais
n1 = int(input('digite o primeiro número: '))
n2 = int(input('digite o segundo número: '))

if n1 > n2:
    print(f'o PRIMEIRO número é maior')
elif n2 > n1:
    print(f'o SEGUNDO número é maior')
else:
    print('não existe valor maior, os números são iguais')