import random

numeros = [];

for i in range(10):
    numeros.append(random.randint(1, 10));

for numero in numeros:
    print(f"Numero: {numero}");
    print(f"Cuadrado: {numero ** 2}");
    print(f"Cubo: {numero ** 3}");