#jokenpô
from random import randint
from time import sleep

escolhas = ('pedra', 'papel', 'tesoura')
maquina = randint(0,2)

print('-=-' * 3) 
print('JOKENPÔ')
print('-=-' * 3)
print('''ESCOLHA SUA JOGADA:
      0 - pedra
      1 - papel
      2 - tesoura''')


jogador = int(input('digite sua escolha: '))

sleep(1)

print('')
print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PÔ')
sleep(1)
print('')

print('computador jogou {}' .format(escolhas[maquina]))
print('jogador jogou {}' .format(escolhas[jogador]))

if jogador == 0 and maquina == 2 or jogador == 2 and maquina == 1 or jogador == 1 and maquina == 0:
    print(f'a escolha do computador foi: {escolhas[maquina]}')
    print('você venceu!')
elif maquina == 0 and jogador == 2 or maquina == 2 and jogador == 1 or maquina == 1 and jogador == 0:
    print(f'a escolha do computador foi: {escolhas[maquina]}')
    print('o computador venceu!')
elif jogador == maquina:
    print(f'a escolha do computador foi: {escolhas[maquina]}')
    print('empatou!')
else:
    print('jogada inválida')