#input valor produto, se será a vista: no dinheiro/cheque=10%desconto, se a vista cartão=5%
#se parcelado, quanta vezes: até 2x no cartão sem juros, se 3x ou mais=20%juros
produto = float(input('digite o valor do produto: R$ '))

pagamento = str(input('a compra será paga a vista ou parcelada? ')).upper()

if pagamento == 'A VISTA':
    avista = str(input('será pago no dinheiro/cheque ou no cartão? ')).upper()
    if avista == 'DINHEIRO' or avista == "CHEQUE":
        print('o seu produto de R${:.2f} terá um desconto de 10% pelo pagamento a vista no dinheiro/cheque e o valor final será de R${:.2f}' .format(produto, produto - (produto * 0.10)))
    elif avista == 'CARTÃO' or avista == 'CARTAO':
        print('o seu produto de R${:.2f} terá um desconto de 5% pelo pagamento a vista no cartão e o valor final será de R${:.2f}' .format(produto, produto - (produto * 0.05)))
    else:
        print('forma de pagamento não identificada')
elif pagamento == 'PARCELADA':
    vezes = int(input('em quantas vezes deseja parcelar a compra? '))
    if vezes <= 2:
        print('seu produto de R${:.2f} será parcelado em {}x SEM JUROS e cada parcela custará R${:.2f}' .format(produto, vezes, produto / vezes))
    else:
        juros = produto + (produto * 0.20)
        print('seu produto de R${:.2f} será parcelado em {}x COM 20% DE JUROS e cada parcela custará R${:.2f}' .format(produto, vezes, juros / vezes))
else:
    print('forma de pagamento não identificada')