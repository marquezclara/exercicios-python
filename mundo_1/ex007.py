#input int com print dobro, triplo e raiz2 .format
n = int(input('digite um número inteiro: '))
print('o dobro de {} é {},\no triplo é {}\ne sua raiz quadrada é {:.2f}' .format(n, (n * 2), (n * 3), (n ** (1/2)))) #raiz quadrada também pode ser encontrada pelo pow(n, (1/2))
#print(f'O dobro de {n} vale {n*2}.\nO triplo de {n} vale {n*3}.\nA raiz quadrada de {n} é igual a {n**(1/2)}.')