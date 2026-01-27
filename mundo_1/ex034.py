#pc choose number. input guess. if else win or loose
from random import randint
from time import sleep

print('-=-' * 20)
print('escolhi um número entre 1 e 10')
print('-=-' * 20)
guess = int(input('tente adivinhar o número que a máquina escolheu entre 1 e 10: '))
print('processando. . .')
sleep(2)
if guess > 10 and guess < 1:
    print('digite um número válido')
else:
    pc = randint(1,10)
    if guess == pc:
        print('parabéns! você acertou')
    else:
        print('você errou, a escolha da máquina foi {}' .format(pc))