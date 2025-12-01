#ler peso de 5 pessoas. print maior e menor peso
pesos = []

for i in range (1, 6):
    peso = float(input('informe o {} peso: ' .format(i)))
    pesos.append(peso)

maiorPeso = max(pesos)
menorPeso = min(pesos)

print(f'o maior peso foi {maiorPeso:.1f}\ne o menor foi {menorPeso:.1f}')