#refazer ex071, perguntando p/ usuário se ele quer mostrar mais termos. prog encerra quando ele disser que quer mostrar 0 termos
print('GERADOR DE PA 3.0')
print('-=-' * 8)

primeiroTermo = int(input('primeiro termo da PA: '))
razao = int(input('razão da PA: '))
qtd = int(input('quantos termos você deseja saber? '))

t = primeiroTermo
c = 1

while c <= qtd:
    print(f'{t} ⭢ ', end='')
    t += razao
    c += 1
print('fim')