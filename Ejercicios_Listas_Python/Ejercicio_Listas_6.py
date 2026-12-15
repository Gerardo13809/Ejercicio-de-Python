meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"];

dias = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];

numero = int(input("Introduce un numero de mes (1-12): "));

if numero >= 1 and numero <= 12:
    print("Mes:", meses[numero - 1]);
    print("Dias:", dias[numero - 1]);
else:
    print("Mes no valido");