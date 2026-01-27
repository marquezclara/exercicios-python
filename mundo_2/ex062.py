#ler frase e dizer se é PALÍNDROMO ou não - desconsiderando espaços
frase = str(input('digite uma frase: ')).strip().upper() #strip nos espaços e upper na frase
palavras = frase.split() #separa cada elemento/palavra
junto = ''.join(palavras) #retorna uma 'palavra' só, sem espaços
inverso = ''

for letra in range(len(junto) -1, -1, -1):
    inverso += junto[letra]
print(f'o inverso de {junto} é {inverso}')
if inverso == junto:
    print('essa frase É um palíndromo')
else:
    print('essa frase NÃO é um palíndromo')