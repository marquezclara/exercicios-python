#sorteio de ordem de 4 alunos. ler e print com a 
import random

n1 = str(input('primeiro aluno: '))
n2 = str(input('segundo aluno: '))
n3 = str(input('terceiro aluno: '))
n4 = str(input('quarto aluno: '))

lista = [n1, n2, n3, n4]
random.shuffle(lista)

print(f'a ordem é {lista}')