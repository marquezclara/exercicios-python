#ler nome, idade e sexo de 4 pessoas. print média de idade, nome do homem mais velho e quantas mulheres têm menos de 20 anos
idades = 0
maiorIdadeHomem = 0
maisVelhoHomem = ''
mulheresMenores = 0

for i in range(1, 5):
    print(f'-----{i}º PESSOA-----')
    nome = str(input('nome: ')).strip()
    idade = int(input('idade: '))
    sexo = str(input('sexo [F/M]: ')).strip()

    idades += idade #variável recebendo idade

    if i == 1 and sexo in 'Mm': #se index 1 = valores assumem posição 1º
        maiorIdadeHomem = idade
        maisVelhoHomem = nome
    elif sexo in 'Mm' and idade > maiorIdadeHomem: #se sexo M e idade > idade posição anterior:
        maiorIdadeHomem = idade
        maisVelhoHomem = nome

    if sexo in 'Ff' and idade < 20: #soma da quantidade de mulheres < 20
        mulheresMenores += 1


mediaIdade = idades / 4 #média idade

print(f'a média de idade do grupo é de {mediaIdade} anos')
print(f'o homem mais velho tem {maiorIdadeHomem} e se chama {maisVelhoHomem}')
print(f'{mulheresMenores} mulheres são menores de 20 anos')
