#input int, programa só para quando usuário digitar '999' - condição final. no final mostrar qnt de números digitados e a soma entre eles (desconsiderando 999)
n = soma = contador = 0
n = int(input('digite um número [999 se quiser parar]: '))

while n != 999:
    soma = soma + n
    contador += 1
    n = int(input('digite um número [999 se quiser parar]: '))
print(f'{contador} números foram digitados e o resultado da soma foi de {soma}')