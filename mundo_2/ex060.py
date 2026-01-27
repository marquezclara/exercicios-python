#ler primeiro termo e razão de uma p.a. e print 10 primeiros termos
termoUm = int(input('insira o primeiro termo da PA: '))
razao = int(input('informe a razão da PA: '))
decimo = termoUm + (10 - 1) * razao #fórmula n ésimo termo de uma pa

for i in range (termoUm, decimo + razao, razao):
    print(i, end=' → ')
print('acabou')