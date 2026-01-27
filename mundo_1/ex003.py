#input, tipo de variável e duas formas de print
n1 = int(input('insira o primeiro número: '))
n2 = int(input('insira o segundo número: '))
s = n1 + n2

print(type(n1))
print(type(n2))
print('a soma é', s)
print('a soma é {}' .format(s))

#print('a soma entre', n1, 'e', n2, 'é de', s)
print('a soma entre {} e {} é {}' .format(n1, n2, s))
