#prog input números inteiros - flag: 999. final c/ print de quantos núm foram digitados e a soma entre eles. -flag
c = s = 0
while True:
    n = int(input('digite um número inteiro (999 para parar): '))
    if n == 999:
        break
    c += 1
    s += n
print(f'{c} números foram digitados, e a soma entre eles é igual a {s}')