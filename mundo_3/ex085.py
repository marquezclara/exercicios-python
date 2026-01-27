#tupla com 20 primeiros colocados do brasileirão na ordem de colocação. a) os primeiros 5 colocados; b) últimos 4; c) lista em ordem alfabética; d) posição do flamengo
times = ('Flamengo', 'Palmeiras', 'Cruzeiro', 'Mirassol', 'Fluminense', 'Botafogo', 'Bahia', 'São Paulo', 'Grêmio', 'Red Bull Bragantino', 'Atlético-MG', 'Santos', 'Corinthians', 'Vasco da Gama', 'Vitória', 'Internacional', 'Ceará', 'Fortaleza', 'Juventude', 'Sport Recife')

#a
print('a) os primeiros 5 colocados são: ')
c = 0
while c < 5:
    time = times[c] 
    print(f'{time} na {c + 1}º posição')
    c += 1
#print(f'os primeiros 5 times são {times[0:5]}')

print('-=-' * 10)

#b
print(f'b) os últimos 4 são: {times[-4:]}')

c = times[-4]
print(c)

print('-=-' * 10)

#c
print(f'c) a tabela em ordem alfabética: {sorted(times)}')

print('-=-' * 10)

#d
posicaoFla = times.index('Flamengo') + 1
print(f'd) a posição do Flamengo é a: {posicaoFla}º')