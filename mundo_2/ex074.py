#input int, programa só para quando usuário digitar '999' - condição final. no final mostrar qnt de números digitados e a soma entre eles (desconsiderando 999)
n = soma = contador = 0

while n != 999:
    n = int(input('digite um número [999 se quiser parar]: '))
    if n != 999:
        soma = soma + n
        contador += 1
print(f'{contador} números foram digitados e o resultado da soma foi de {soma}')