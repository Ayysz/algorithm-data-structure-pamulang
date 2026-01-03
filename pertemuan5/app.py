import random

#  program array 1 dimensi
def array_numerik():
    # declare array
    numbers = []

    print("============== INPUT ARRAY NUMERIK ==============")
    n = int(input("Masukan jumlah elemen array: "))

    print("\nMasukan Angka")
    for i in range(n):
        while True:
            try:
                angka = float(input(f"Angka ke-{i+1}: "))
                numbers.append(angka)
                break
            except Exception as e:
                print("=============[ERROR]===========")
                print("Masukan angka yang valid")
                print("Trace: ", e)
                print("=================================")
                continue
    
    # Menampilkan hasil array
    print("\n" + "="*50)
    print(f"Hasil Array: {numbers}")
    print("="*50 + "\n")
    
    # Menghitung jumlah elemen array
    print(f"Jumlah elemen array: {len(numbers)}")
    print("="*50 + "\n")
    
    # Menghitung total elemen array
    total = sum(numbers)
    print(f"Total elemen array: {total}")

def matriks_dasar():
    # declare array matriks
    matriks = []

    print("="*10+" program matriks 2 dimensi "+"="*10)

    # input kolom dan baris matriks
    baris = int(input("Masukan jumlah baris matriks: "))
    kolom = int(input("Masukan jumlah kolom matriks: "))

    # Input elemen matriks
    print(f"Masukan elemen matriks {baris}x{kolom}")

    for i in range(baris):
        baris_arr = []
        print(f"Baris ke-{i+1}")

        for j in range(kolom):
            # elemen = float(input(f"Elemen ke-{j+1}: "))
            elemen = random.randint(1, 100)
            baris_arr.append(elemen)
        matriks.append(baris_arr)
    
    # Menampilkan hasil matriks
    print("\n" + "="*50)
    print(f"Hasil Matriks: {matriks}")
    print("="*50)

    for i in range(baris):
        for j in range(kolom):
            print(f"{matriks[i][j]:<4}", end="")
        print()

    print("="*50)
    print(f"Jumlah elemen matriks Baris {baris} dan Kolom {kolom}")

# Program array 2 dimensi
print("Pilihan Program\n"+ "1. program array 1 dimensi \n"+ "2. program matriks 2 dimensi")
plihan = int(input("Pilih program: "))
if plihan == 1:
    array_numerik()
elif plihan == 2:
    matriks_dasar()
else:
    print("Pilihan tidak valid")
