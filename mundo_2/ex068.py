#refazer ex034. input jogador até adivinhar - final mostrando quantidade de palpites necessários
from random import randint
from time import sleep

print('=-=-=-=-=-JOGO DA ADIVINHAÇÃO-=-=-=-=-=')
print('Tente adivinhar a escolha do COMPUTADOR')
print('=-=' * 13)

palpites = 0

pc = randint(1,2)
n = int(input('escolha entre 1 e 10: '))

if n == pc:
    palpites += 1

while n != pc:
    if n <= 10 and n >= 1:
        if n < pc:
            sleep(0.5)
            n = int(input('mais... tente novamente: '))
            palpites += 1
        else:
            sleep(0.5)
            n = int(input('menos... tente novemente: '))
            palpites += 1
    else:
        sleep(0.5)
        n = int(input('número inválido! escolha novamente: '))
        palpites += 1
        
sleep(0.5)

print(f'acertou! a escolha do computador foi {pc}')
print(f'foram necessários {palpites} palpites para acertar')