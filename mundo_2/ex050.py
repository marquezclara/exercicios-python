#input 3 retas. print if retas podem formar um triângulo
#que tipo de triângulo será formado: equilátero: tudo =, isósceles: 2=, escaleno: dif
print('-=-' * 10)
print('analisador de triângulos')
print('-=-' * 10)

a = int(input('digite o comprimento do primeira segmento: '))
b = int(input('digite o comprimento do segunda segmento: '))
c = int(input('digite o comprimento do terceira segmento: '))

if a + b > c and a + c > b and b + c > a:
    print('essas retas podem formar um triãngulo')
    if a == b == c:
        print('será formado um triângulo EQUILÁTERO')
    elif a == b or b == c or a == c:
        print('será formado um triângulo ISÓSCELES')
    else:
        print('será formado um triângulo ESCALENO')
else:
   print('essas retas NÃO podem formar um triângulo')