numeros = [];

numero = int(input("Introduce un numero: "));

while numero >= 0:
    numeros.append(numero);
    numero = int(input("Introduce un numero: "));

print("Numeros guardados:", numeros);