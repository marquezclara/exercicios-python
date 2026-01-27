#input qtd de km percorridos, qtd de dias - dia=60$ km=0.15$ - valor do aluguel
km = float(input('quantos Km percorridos? '))
dia = int(input('quantos dias alugado? '))

print('valor km rodado: {:.2f}\nvalor quantidade de dias: {}\no valor a pagar pelo aluguel do carro é de {:.2f}' .format(km*0.15, dia*60, km*0.15 + dia*60))