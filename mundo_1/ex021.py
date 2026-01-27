#input ângulo qualquer. print seno, coss e tang
import math

ang = float(input('insira o ângulo: '))

seno = math.sin(math.radians(ang))
cos = math.cos(math.radians(ang))
tang = math.tan(math.radians(ang))

print(f'o seno do ângulo {ang} é igual a {seno :.2f}\no cosseno {cos :.2f}\ne a tangente {tang :.2f}')