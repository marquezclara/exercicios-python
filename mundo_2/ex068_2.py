#refazer ex034. input jogador até adivinhar - final mostrando quantidade de palpites necessários
from random import randint

pc = randint(1,10)

print('=-=-=-=-=-JOGO DA ADIVINHAÇÃO-=-=-=-=-=')
print('Tente adivinhar a escolha do COMPUTADOR')
print('=-=' * 13)

acertou = False
palpites = 0

while not acertou:
    n = int(input('escolha entre 1 e 10: '))
    palpites += 1
    if n == pc:
        acertou = True
    else:
        if n > pc:
            print('menos... tente mais uma vez')
        elif n < pc:
            print('mais... tente novamente')

print(f'acertou com {palpites} tentativas')