#input Nome Inteiro. print upper, lower, len no space, count 1º nome
n = str(input('digite seu nome: ')).strip()

print('em maiúsulas: {}' .format(n.upper()))
print('em minúsculas: {}' .format(n.lower()))
print('possui {} letras' .format(len(n) - n.count(' ')))
print('com {} letras no primeiro nome' .format(n.find(' '))) #numeração onde o programa encontra o primeiro espaço " "

separado = n.split()
print('seu primeiro nome é {} e possui {} letras' .format(separado[0], len(separado[0]))) #separado [0] = elemento Zero da sentença = primeiro nome/palavra