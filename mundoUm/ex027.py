#input nomeCidade. check Santo in variável 0
c = str(input('digite o nome de uma cidade: ')).strip()
santo = c[:5].upper() == 'SANTO'

print('o nome dessa cidade começa com "santo"? {}' .format(santo))