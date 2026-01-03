def get_valid_nilai(type):
    while True:
        try:
            nilai = float(input(f"Masukan nilai {type} \t : "))
            if nilai < 0 or nilai > 100:
                raise ValueError("Nilai harus antara 0 dan 100")
            return nilai
        except ValueError as e:
            print(f"Input tidak valid: {e}")


def soal1():
    print("=" * 3, "SOAL 1: PROGRAM PERHITUNGAN NILAI MAHASISWA", "=" * 3)

    mahasiswa = {"Nama": "", "NIM": "", "NILAI": {"UTS": 0, "UAS": 0, "Tugas": 0}}

    mahasiswa["Nama"] = input("Masukan nama \t\t : ")
    mahasiswa["NIM"] = input("Masukan NIM \t\t : ")
    mahasiswa["NILAI"]["UTS"] = get_valid_nilai("UTS")
    mahasiswa["NILAI"]["UAS"] = get_valid_nilai("UAS")
    mahasiswa["NILAI"]["Tugas"] = get_valid_nilai("Tugas")

    print(
        "\n",
        "=" * 5,
        "HASIL PERHITUNGAN",
        "=" * 5,
    )

    for key, value in mahasiswa.items():
        if key == "NILAI":
            for key, nilai in value.items():
                print(f"NILAI {key} \t\t: {nilai}")
        else:
            print(f"{key} \t\t\t: {value}")

    avg = sum(mahasiswa["NILAI"].values()) / len(mahasiswa["NILAI"])
    grade = "A"
    if avg >= 90:
        grade = "A"
    elif avg >= 80:
        grade = "B"
    elif avg >= 70:
        grade = "C"
    elif avg >= 60:
        grade = "D"
    else:
        grade = "E"

    print(f"\nNilai rata-rata \t: {avg:.2f}")
    print(f"Grade \t\t\t: {grade}")
    print(
        f"Keterangan\t\t: {'Lulus' if grade != 'D' or grade != 'E' else 'Tidak Lulus'}"
    )


def soal2():
    print("=" * 3, "SOAL 2: PROGRAM PERHITUNGAN NILAI MAHASISWA", "=" * 3)

    total_array = int(input("Masukan jumlah elemen array : "))
    nilai = []

    for i in range(total_array):
        nilai.append(int(input(f"Elemen {i + 1}: ")))

    print("Array yang di input \t: ", nilai)
    print("Panjang array \t\t: ", len(nilai))
    print("Tipe data \t\t: ", type(nilai))


def main():
    while True:
        print("=" * 15)
        choice = int(input("Pilih program (1/2) \n> "))
        if choice == 1:
            soal1()
        elif choice == 2:
            soal2()
        else:
            print("Pilihan tidak valid")
    print("Program selesai")


main()
