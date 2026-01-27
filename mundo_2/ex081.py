#input nome e preço de produtos; usuário quer continuar s/n
#if n = print a) total gasto na compra; b) quantos produtos custam mais de R$1000; c) nome do produto mais barato
total = maiorMil = menor = cont = 0
barato = ' '

print('-=-' * 5)
print('MAGAZINE PYTHON')
print('-=-' * 5)

while True:
    produto = str(input('insira o nome do produto: '))
    preco = float(input('insira o valor do produto: R$ '))
    cont += 1
    total += preco
    if preco > 1000:
        maiorMil += 1
    if cont == 1 or preco < menor:
        menor = preco
        barato = produto
    resposta = ' '
    while resposta not in "SN":
        resposta = str(input('deseja continuar?\nS/N: ')).upper().strip()[0]
    if resposta == "N":
        break
print(f'''total gasto na compra: R${total:.2f}
produtos que custam mais de R$1000: {maiorMil}
produto mais barato foi {barato} e custou R${menor:.2f}''')