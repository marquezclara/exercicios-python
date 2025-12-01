#soma de todos os num ímpares múltiplos de 3 entre 1 e 500
s = 0
cont = 0
for i in range(1, 501, 2):
    if i % 3 == 0:
        cont += 1
        s += i
print(f'a soma de todos os {cont} valores ímpares múltiplos de 3 é {s}')