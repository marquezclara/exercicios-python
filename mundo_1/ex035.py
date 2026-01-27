#input km/h de um carro. if >80km = multa. multa = $7 por km acima
km = float(input('a quantos km/h o seu carro estava? '))

if km > 80:
    multa = (km - 80) * 7
    print('multado! você excedeu o limite permitido de 80km/h')
    print('a multa sera no valor de R${:.2f}' .format(multa))

print('dirija com segurança!')