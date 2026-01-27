#contagem regressiva de 10 a 0 c/ pausa de 1seg. print "feliz ano novo"
from time import sleep

print('-=-' * 7)
print('CONTAGEM REGRESSIVA')
print('-=-' * 7)
for i in range(10, -1, -1):
    print(i)
    sleep(1)
print('-=-' * 6)
print('FELIZ ANO NOVO!')
print('-=-' * 6)