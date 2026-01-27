#input 3 retas. print if retas podem formar um triângulo
print('-=-' * 10)
print('analisador de triângulos')
print('-=-' * 10)

a = int(input('digite o comprimento do primeira segmento: '))
b = int(input('digite o comprimento do segunda segmento: '))
c = int(input('digite o comprimento do terceira segmento: '))

if a + b > c and a + c > b and b + c > a:
    print('essas retas podem formar um triãngulo')
else:
    print('essas retas NÃO podem formar um triângulo')