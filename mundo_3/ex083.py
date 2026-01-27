#tuplas
#após definidas, são imutáveis
lanche = ('hambúrguer', 'suco', 'pizza', 'pudim')
print(lanche)
print(sorted(lanche)) #ordenado
print(lanche[1])
print(lanche[-2]) #regressivo
print(lanche[1:3])#entre 1 e 2
print(lanche[2:]) #a partir do 2
print(lanche[:2]) #do começo até o 2
print(lanche[-3:]) #a partir do regressivo até o final
print(sorted(lanche))

print(len(lanche))

for c in lanche:
    print(f'eu vou comer {c}')

for pos, comida in enumerate(lanche): #variável para enumerate&tupla
    print(f'vou comer {comida} na posição {pos}')

for i in range(0, len(lanche)):
    print(f'vou comer {lanche[i]} na posição {i}')

a = (2, 5, 4)
b = (5, 8, 1, 2)
c = b + a
print(a)
print(b)
print(c)
print(len(c))
print(c.count(2)) #contagem de elemento
print(c.index(8))
print(c.index(2))
print(c.index(2, 4)) #contagem de elemento a partir de uma posição - deslocamento

pessoa = ('gustavo', 38, 'M', 90.8)
del(pessoa)
#print(pessoa)