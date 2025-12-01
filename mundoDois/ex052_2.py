#input valor produto, se será a vista: no dinheiro/cheque=10%desconto, se a vista cartão=5%
#se parcelado, quanta vezes: até 2x no cartão sem juros, se 3x ou mais=20%juros
print('{:=^40}' .format(' LOJA '))
produto = float(input('informe o valor do produto: R$'))

print('-=-' * 11)
print('''COMO DESEJA REALIZAR O PAGAMENTO:
      1 - a vista
      2 - parcelado''')
print('-=-' * 11)

pagamento = int(input('digite sua escolha: '))

if pagamento == 1:
    print('-=-' * 18)
    print('''A VISTA:
          1 - no dinheiro/cheque, com 10% de desconto
          2 - no cartão, com 5% de desconto''')
    print('-=-' * 18)
    avista = int(input('digite sua escolha: '))
    if avista == 1:
        print(f'valor do produto: {produto :.2f}\nvalor final com 10% de desconto: {produto - (produto * 0.10) :.2f}')
    elif avista == 2:
        print(f'valor do produto: {produto :.2f}\nvalor final com 5% de desconto: {produto - (produto * 0.05) :.2f}')
    else:
        print('forma de pagamento não identificada')
elif pagamento == 2:
    print('-=-' * 16)
    print('''PARCELADO:
          1 - em até 2x SEM juros
          2 - a partir de 3x COM 20% de juros''')
    print('-=-' * 16)
    parcelado = int(input('digite sua escolha: '))
    if parcelado == 1:
        print(f'valor do produto: {produto :.2f}\nparcelado em 2x SEM juros de {produto / 2 :.2f}')
    elif parcelado == 2:
        vezes = int(input('em quantas vezes deseja parcelar - A PARTIR DE 3: '))
        if vezes <= 2:
            print('escolha não identificada')
        else:
            print(f'valor do produto: {produto :.2f}\nvalor final parcelado em {vezes}x COM 20% juros: {produto + (produto * 0.20) :.2f}\nvalor das parcelas: {(produto + (produto * 0.20)) / vezes :.2f}')
else:
    print('forma de pagamento não identificada')