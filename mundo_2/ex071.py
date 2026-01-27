#refazer ex060. input termo e razão de p.a. - print 10 primeiros termos. while
print('GERADOR DE PA')
print('-=-' * 8)
primeiroTermo = int(input('insira o primeiro termo da PA: '))
razao = int(input('informe a razão da PA: '))
t = primeiroTermo
cont = 1

while cont <= 10:
    print(f'{t} ⭢ ', end='')
    t += razao
    cont += 1
print('fim')