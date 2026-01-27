#ler 6 números int e mostrar a soma somente dos pares. impar = desconsiderar
s = 0
cont = 0
for i in range(6):
    n = int(input(f'digite o {i} número INTEIRO: '))
    if n % 2 == 0:
        cont = cont + 1
        s = s + n
print(f'a soma dos {cont} números pares é igual a: {s}')