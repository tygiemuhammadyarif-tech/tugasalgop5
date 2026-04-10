# Operasi Array 2 Dimensi (Matriks)

# Matriks A
A = [
    [1, 2],
    [3, 4]
]

# Matriks B
B = [
    [5, 6],
    [7, 8]
]

# Penjumlahan Matriks
print("Hasil Penjumlahan:")
for i in range(len(A)):
    for j in range(len(A[0])):
        print(A[i][j] + B[i][j], end=" ")
    print()

# Pengurangan Matriks
print("\nHasil Pengurangan:")
for i in range(len(A)):
    for j in range(len(A[0])):
        print(A[i][j] - B[i][j], end=" ")
    print()

# Perkalian Matriks
print("\nHasil Perkalian:")
hasil = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]

for i in range(len(A)):
    for j in range(len(B[0])):
        for k in range(len(B)):
            hasil[i][j] += A[i][k] * B[k][j]

for baris in hasil:
    for nilai in baris:
        print(nilai, end=" ")
    print()