#refazer ex. tabuada usando laço FOR
n = int(input('digite um número para descobrir sua tabuada: '))
for i in range(11):
    print('{} x {:2} = {:2}' . format(n , i, n * i))
