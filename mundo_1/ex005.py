#tipos de variavel.is
n = input('digite algo: ')
print('o tipo primitivo desse valor é', type (n))
print('é um número?', n.isnumeric())
print('é alfabético?', n.isalpha())
print('é alfanumérico?', n.isalnum())
print('está em maiúsculas?', n.isupper())
print('está em minúsculas?', n.islower())
print('está capitalizado?', n.istitle())