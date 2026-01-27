#laços de repetição, iterações com WHILE
for i in range(1, 10):
    print(i)
print('fim')
#programas c/ a mesma finalidade - final definido
i = 1
while i < 10:
    print(i)
    i += 1
print('fim')

#uso do while: enquanto n != 0, o programa segue
n = 1
while n != 0:
    n = int(input('insira um valor: '))
print('fim')

#enquanto r = S, programa segue
r = 'S'
while r == 'S':
    n = int(input('digite um valor: '))
    r = str(input('deseja continuar? [S/N]: ')).upper()
print('fim')

n = 1
par = 0
impar = 0
while n != 0:
    n = int(input('digite um valor: '))
    if n != 0:
        if n % 2 == 0:
            par += 1
        else:
            impar += 1
print(f'você digitou {par} números pares e {impar} números ímpares')