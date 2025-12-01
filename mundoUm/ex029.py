#input frase qualquer. print count "a", 1º posição que apareça prim & ult
frase =  str(input('digite uma frase: ')).upper().strip()

print('a letra "a" aparece {} vezes na frase' .format(frase.count('A')))
print('a primeira vez que ela aparece é na posição {}' .format(frase.find('A')+1)) #primeira aparição
print('e a última vez é na posição {}' .format(frase.rfind("A")+1)) #últ, find pela direita