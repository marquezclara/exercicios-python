#ler peso de 5 pessoas. print maior e menor peso
maior = 0
menor = 0

for i in range (1, 6):
    peso = float(input('informe o {}º peso: ' .format(i)))
    if i == 1:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso

print(f'o maior peso foi {maior}\ne o menor foi {menor}')