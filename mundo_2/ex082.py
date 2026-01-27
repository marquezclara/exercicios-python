#caixa eletrônico - input valor a ser sacado (int); programa print quantas cédulas de cada valor serão entregues
#R$50, R$20, R$10, R$1
print('-*-' * 6)
print('CAIXA ELETRÔNICO')
print('-*-' * 6)


valor = int(input('informe o valor do saque: R$ '))
total = valor
cedula = 50
totalCed = 0
while True:
    if total >= cedula:
        total -= cedula
        totalCed += 1
    else:
        if totalCed > 0:
            print(f'total de {totalCed} de R${cedula}')
        if cedula == 50:
            cedula = 20
        elif cedula == 20:
            cedula = 10
        elif cedula == 10:
            cedula = 1
        totalCed = 0
        if total == 0:
            break