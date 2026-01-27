#input 3 números. maior e menor
n1 = int(input('digite o primeiro número: '))
n2 = int(input('digite o segundo número: '))
n3 = int(input('digite o terceiro número: '))

'''lista = (n1, n2, n3)
print(lista)
print('o menor número é {}\ne o maior é {}' .format(min(lista), max(lista)))'''

#testando o menor número
menor = n1
if n2 < n1 and n2 < n3:
    menor = n2
if n3 < n1 and n3 < n2:
    menor = n3

#testando o maior número
maior = n1
if n2 > n1 and n2 > n3:
    maior = n2
if n3 > n1 and n3 > n2:
    maior = n3

print(f'o menor número é o {menor} e o maior é {maior}')