#tupla preenchida com números por extenso de 0 a 20. input n (0, 20) e print com o nome por extenso
numeros = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze', 'quatorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove', 'vinte')

n = int(input('digite um número entre 0 e 20: '))

while n < 0 or n > 20:
    n = int(input('tente novamente. digite um número entre 0 e 20: '))
print(f'você digitou o número {numeros[n]}')