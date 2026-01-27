#input sexo - only F/M. se estiver errado, input until F or M
sexo = str(input('informe seu sexo [F/M]: ')).strip().upper()[0]

while sexo not in 'FM':
    sexo = str(input('dados inválidos. por favor, informe seu sexo [F/M]: ')).strip().upper()[0]
print(f'sexo {sexo} registrado com sucesso')