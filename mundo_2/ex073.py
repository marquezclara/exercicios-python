#input n int, print n primeiros elementos de uma SEQUÊNCIA FIBONACCI
print('-=-' * 7)
print('SEQUÊNCIA FIBONACCI')
print('-=-' * 7)
n = int(input('quantos elementos deseja saber? '))
t1 = 0
t2 = 1
cont = 3
print('~' * 30)
print(f'{t1} ⭢ {t2} ⭢ ', end='') #t1 e t2 sempre serão 0 e 1

while cont <= n:
    t3 = t1 + t2
    print(f'{t3} ⭢ ', end='')
    t1 = t2
    t2 = t3
    cont += 1
print('fim')