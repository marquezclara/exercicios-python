#impar/par. break quando jogador perder, print total vitórias consecutivas
#input valor. input par ou impar p/i. resultado pc, jogador e total - game over
from random import randint
from time import sleep

vitorias = 0

while True:
    n = int(input('escolha um número entre 0 e 10: '))
    if n < 0 or n > 10:
        print('número inválido!')
    else:
        imPar = ' '
        while imPar not in 'PI':
            imPar = str(input('Par ou Ímpar: ')).upper().strip()[0]
        pc = randint(0,10)
        sleep(0.5)
        print('calculando . . .')
        sleep(1)
        if imPar == 'P':
            resultado = n + pc
            if resultado % 2 == 0:
                vitorias += 1
                print('-' * 25)
                print(f'''você GANHOU!
sua escolha: {n}
escolha do computador: {pc}
resultado: {resultado}''')
                print('-' * 25)
            else:
                print('-' * 25)
                print(f'''você PERDEU!
sua escolha: {n}
escolha do computador: {pc}
resultado: {resultado}''')
                print('-' * 47)
                break
        else:
            resultado = n + pc
            if resultado % 2 != 0:
                vitorias += 1
                print('-' * 25)
                print(f'''você GANHOU!
sua escolha: {n}
escolha do computador: {pc}
resultado: {resultado}''')
                print('-' * 25)
            else:
                print('-' * 25)
                print(f'''você PERDEU!
sua escolha: {n}
escolha do computador: {pc}
resultado: {resultado}''')
                print('-' * 47)
                break
print(f'GAME OVER! você obteve {vitorias} vitórias consecutivas')
print('-' * 47)