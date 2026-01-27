#condições: bloco e linha
tempo = int(input('quantos anos tem seu carro? '))
if tempo <=3: #condição composta
    print('carro novo')
else:
    print('carro velho')
print('---FIM---')

print('carro novo' if tempo <=3 else 'carro velho') #condição simpificada