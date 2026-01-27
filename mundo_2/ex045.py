#prog ler um num int e pedir p escolher a base de conversão
#1 = binário, 2 = octal, 3 = hexadecimal
n = int(input('digite um número inteiro: '))

print('''ESCOLHA A BASE DE CONVERSÃO: 
      1 - binário
      2 - octal
      3 - hexadecimal''')

escolha = int(input('digite a sua escolha: '''))

if escolha == 1:
    print(f'o número {n} convertido para BINÁRIO é igual a {bin(n)[2:]}')
elif escolha == 2:
    print(f'o número {n} convertido para OCTAL é igual a {oct(n)[2:]}')
elif escolha == 3:
    print(f'o número {n} convertido para HEXADECIMAL é igual a {hex(n)[2:]}')
else:
    print('opção inválida')