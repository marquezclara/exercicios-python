#input Nome. print primeiro e últ nome separado
n = str(input('digite seu nome: ')).strip()
nsplt = n.split()
print('seu primeiro nome é {}' .format(nsplt[0]))
print('seu último nome é {}' .format(nsplt[len(nsplt)-1])) #últ índice