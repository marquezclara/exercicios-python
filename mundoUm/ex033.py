#input 2 notas, check média c/ condições if/else
n1 = float(input('digite a primeira nota: '))
n2 = float(input('digite a segunda nota: '))
media = (n1 + n2) / 2

print('sua média foi de: {:.1f}' .format(media))

if media >= 6:
    print('parabéns!')
else:
    print('estude mais')