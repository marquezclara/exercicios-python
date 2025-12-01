#input notas e calcular média. <5 = reprovado, 5-6.9 = recuperação, >=7 = aprovado
n1 = float(input('digite a primeira nota: '))
n2 = float(input('digite a segunda nota: '))

media = (n1 + n2) / 2

if media < 5:
    print(f'reprovado. sua média foi de {media :.1f}')
elif 5 <= media < 7:
    print(f'recuperação. sua média foi de {media :.1f}')
else:
    print(f'aprovado! sua média foi de {media :.1f}')