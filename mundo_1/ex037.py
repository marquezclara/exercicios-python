#input distância km de uma viagem. passagem cobrada: 0,50 por km viag ate 200km, else 0,45
distancia = int(input('qual a distância da viagem em km? '))

if distancia <= 200:
    print('valor da sua passagem para sua viagem de {}km será de R${:.2f}' .format(distancia, distancia * 0.50))
else:
    print('valor da sua passagem para sua viagem de {}km será de R${:.2f}' .format(distancia, distancia * 0.45))