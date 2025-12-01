#manipulação de texto
frase = 'Curso em Vídeo Python'
frase2 = '   Aprenda Python  '

print(frase[9:14]) #último valor não entra
print(frase[9:21:2]) #posições de 9 a 20 pulando de 2 em 2
print(frase[:5]) #sem valor no início=0
print(frase[15:]) #sem valor final=último

print(len(frase)) #lenght
print(frase.count('o')) #contar quantas vezes a variável aparece
print(frase.count('o', 0, 13)) #determinando range
print(frase.find('deo')) #indica a posição
print(frase.find('android')) #-1 = indica a não existência da variável
print('Curso' in frase) #true or false
print(frase.replace('Python', 'Android'))
print(frase.upper()) #maiúsculas
print(frase.lower()) #minúsculas
print(frase.capitalize()) #apenas a primeira letra maiúsc
print(frase.title()) #letra maiúsc em Cada Palavra
print(frase.split()) #refaz índices, gerando uma lista com as palavras separadas

print(frase2)
print(frase2.strip()) #retira espaços indevidos
print(frase2.rstrip()) #retira espaços somente do lado R
print(frase2.lstrip()) #retira espaços somente do lado L

print('''Lorem Ipsum is simply dummy text of the printing and typesetting industry.
Lorem Ipsum has been the industry's standard dummy text ever since the 1500s,
when an unknown printer took a galley of type and scrambled it to make a type
specimen book. It has survived not only five centuries, but also the leap into
electronic typesetting, remaining essentially unchanged. It was popularised in
the 1960s with the release of Letraset sheets containing Lorem Ipsum passages,
and more recently with desktop publishing software like Aldus PageMaker including
versions of Lorem Ipsum.''')