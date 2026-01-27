#ler num int e perguntar se usuário quer continuar - break quando N. mostrar média entre todos os valores digitados, maior e menor num
lista = []
r = 'S'
contador = 0
soma = 0

while r == 'S':
    n = int(input('digite um número: '))
    lista.append(n)
    contador += 1
    soma += n
    maior = max(lista)
    menor = min(lista)
    if contador == 1:
        maior = menor = n
    r = str(input('deseja continuar? [S/N]: ')).upper().strip()[0]
media = soma / contador
print(f'a média entre os valores digitados foi de {media:.1f}\no maior número da lista foi {maior}\ne o menor foi {menor}')