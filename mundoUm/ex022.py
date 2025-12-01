#sorteio de aluno(4) para apagar o quadro. ler nome e sortear o escolhido
import random

n1 = str(input('primeiro aluno: '))
n2 = str(input('segundo aluno: '))
n3 = str(input('terceiro aluno: '))
n4 = str(input('quarto aluno: '))
lista = [n1, n2, n3, n4]
choice = random.choice(lista)
print(f'o aluno foi escolhido foi: {choice}')