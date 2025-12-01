#input peso&altura, calcular IMC e mostrar status
#<18.5: abaixo do peso, 18.5-25: peso ideal, 25-30: sobrepeso, 30-40: obesidade, >40: obesidade mórbida
peso = float(input('informe seu peso: '))
altura = float(input('agora informe sua altura: '))

imc = peso / (altura * altura)

if imc < 18.5:
    print(f'seu peso é {peso}kg\nsua altura é {altura}m\ne de acordo com o seu IMC: {imc:.1f}, você está ABAIXO DO PESO')
elif imc >= 18.5 and imc <= 24.9:
    print(f'seu peso é {peso}kg\nsua altura é {altura}m\ne de acordo com o seu IMC: {imc:.1f}, você está com o PESO IDEAL')
elif imc >= 25 and imc <= 29.9:
    print(f'seu peso é {peso}kg\nsua altura é {altura}m\ne de acordo com o seu IMC: {imc:.1f}, você está com SOBREPESO')
elif imc >= 30 and imc <= 40:
    print(f'seu peso é {peso}kg\nsua altura é {altura}m\ne de acordo com o seu IMC: {imc:.1f}, você está com OBESIDADE')
else:
    print(f'seu peso é {peso}kg\nsua altura é {altura}M\ne de acordo com o seu IMC: {imc:.1f}, você está com OBESIDADE MÓRBIDA')