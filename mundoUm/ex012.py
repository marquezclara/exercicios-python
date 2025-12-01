#input largura e altura de uma parede, calcular área e qtd de tinta para pintar. 1L = 2m2
altura = float(input('infome a altura da parede: '))
largura = float(input('informe a largura da parede: '))

area = altura * largura
tinta = area / 2
print(f'a área da parede é de {area :.2f}m2 e será necessário {tinta :.2f}L de tinta para pintá-la')