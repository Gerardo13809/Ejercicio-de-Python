import random

numeros = [];

for i in range(10):
    numeros.append(random.randint(1, 10));

numeros.sort();

print("Numeros ordenados:", numeros);