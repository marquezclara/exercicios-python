#jokenpô
from random import choice
from time import sleep

escolhas = ['pedra', 'papel', 'tesoura']

print('-=-' * 3)
print('JOKENPÔ')
print('-=-' * 3)

print('ESCOLHA: pedra, papel ou tesoura')

jogador = str(input('digite sua escolha: ')).lower()

maquina = choice(escolhas)
sleep(1)

if jogador == 'pedra' and maquina == 'tesoura' or jogador == 'tesoura' and maquina == 'papel' or jogador == 'papel' and maquina == 'pedra':
    print(f'a escolha do computador foi: {maquina}')
    print('você venceu!')
elif maquina == 'pedra' and jogador == 'tesoura' or maquina == 'tesoura' and jogador == 'papel' or maquina == 'papel' and jogador == 'pedra':
    print(f'a escolha do computador foi: {maquina}')
    print('o computador venceu!')
elif jogador == maquina:
    print(f'a escolha do computador foi: {maquina}')
    print('empatou!')
else:
    print('escolha não identificada')