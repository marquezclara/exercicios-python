#condições aninhadas - estruturas condicionais dentro de estruturas condicionais
nome = str(input('qual é o seu nome? '))

if nome == 'maria':
    print('seu nome é babado')
elif nome == 'pedro' or nome == 'joão':
    print('seu nome é bem comum')
else:
    print('bom dia!')