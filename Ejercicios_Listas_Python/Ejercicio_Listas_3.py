notas = [];

for i in range(5):
    nota = float(input("Introduce una nota: "));
    notas.append(nota);

print("Todas las notas:", notas);

media = sum(notas) / 5;

print("Nota media:", media);
print("Nota mas alta:", max(notas));
print("Nota mas baja:", min(notas));