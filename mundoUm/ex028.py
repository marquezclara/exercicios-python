#input Nome. check Silva in variável
n = str(input('digite seu nome: ')).strip()
if 'silva' in n:
    print('sim, você tem "Silva" no nome')
else:
    print('você não tem "Silva" no nome')
print('você tem silva no nome? {}' .format('silva' in n))