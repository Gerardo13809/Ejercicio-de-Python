lista1 = [];
lista2 = [];

for i in range(5):
    palabra = input("Introduce una palabra: ");
    lista1.append(palabra);

for i in range(4, -1, -1):
    lista2.append(lista1[i]);

print(f"Lista original: {lista1}");
print(f"Lista invertida: {lista2}");