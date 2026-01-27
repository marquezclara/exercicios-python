#input idade e sexo; a cada pessoa cadastrada, input se usuário quer continuar
#if não = print a) quantas pessoas tem mais de 18 anos; b) quantos homens cadastrados; c) quantas mulheres tem menos de 20 anos
maioridade = 0
homens = 0
mulher20 = 0

print(f'CADASTRO DE PESSOAS')

while True:
    idade = int(input('informe a idade: '))
    
    sexo = ' '
    while sexo not in 'FM':
        sexo = str(input('informe o sexo F/M: ')).upper().strip()[0]
    if idade > 18:
        maioridade += 1
    if sexo == 'M':
        homens += 1
    if sexo == 'F' and idade < 20:
        mulher20 += 1
    resposta = ' '
    while resposta not in 'SN':
        resposta = str(input('deseja continuar?\nS/N: ')).upper().strip()[0]
    if resposta == 'N':
        break

print(f'''{maioridade} pessoas com mais de 18 anos foram cadastradas
{homens} homens foram cadastrados
{mulher20} mulheres com menos de 20 anos foram cadastradas''')