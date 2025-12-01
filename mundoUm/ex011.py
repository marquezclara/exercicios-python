#input quantia no banco para compra de dólar. us$1,oo=r$3,27
r = float(input('insira o valor disponível para a compra: R$'))

dolares = r / 3.27

print(f'é possível comprar U${dolares :.2f} com esse valor')