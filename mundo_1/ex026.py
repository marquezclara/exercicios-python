#input from 0 to 9999. print dígitos separados, unidade-dezena-centena-milhar
n = int(input('digite um número: '))

u = n // 1 % 10
d = n //10 % 10
c = n // 100 % 10
m = n // 1000 % 10

print('analisando o número: {}' .format(n))
print('unidade: {}' .format(u))
print('dezena: {}' . format(d))
print('centena: {}' .format(c))
print('milhar: {}' .format(m))