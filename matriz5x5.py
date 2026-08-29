matriz = []

for i in range(5):
    fila = []
    for j in range(5):
        valor = int(input(f"Ingrese el valor para [{i}][{j}]: "))
        fila.append(valor)
    matriz.append(fila)

print("\nMatriz ingresada:")

for fila in matriz:
    for valor in fila:
        print(valor, end="\t")
    print()