import pandas as pd
import os

header = """
===================================
    DATASET SORTING PROGRAM
===================================
"""

menu = """
    1.Tampilkan Dataset
    2.Sort by Single Column
    3.Sort by Multiple Columns
    4.Reset Dataset
    5.Keluar
:> """


def main():
    column_subset = ["nama", "umur", "gaji", "departemen"]
    available_columns = " | ".join(map(str, column_subset))
    hint = f"Nama column yang tersedia \n{available_columns}"

    df = pd.read_csv("dataset_uas_algo.csv", usecols=column_subset, nrows=5)
    

    while True:
        _ = os.system('cls')
        print(header)
        try:
            input_user = int(input(menu))
        except ValueError:
            print("Masukan harus berupa angka")
            input("\nTekan Enter untuk kembali...")
            continue
    
        match input_user:
            case 1:
                print(df.head())
                input("\nTekan Enter untuk kembali...")
            case 2:
                print(hint)
                column = input("Masukkan kolom yang ingin diurutkan: ").strip()
                # handler column by column_subset
                if column in column_subset:
                    df.sort_values(by=column, inplace=True)
                    print(df.head())
                else:
                    print("Kolom tidak valid")
                input("\nTekan Enter untuk kembali...")
            case 3:
                print(hint)
                columns = [c.strip() for c in input(
                    "Masukkan kolom yang ingin diurutkan (pisahkan dengan koma ,): "
                ).split(",") if c.strip()]
                # handler column by column_subset
                if columns and all(col in column_subset for col in columns):
                    df.sort_values(by=columns, inplace=True)
                    print(df.head())
                else:
                    print("Kolom tidak valid")
                input("\nTekan Enter untuk kembali...")
            case 4:
                df = pd.read_csv("dataset_uas_algo.csv", usecols=column_subset, nrows=5)
                print(df.head())
                break
            case 5:
                break
            case _:
                print("Pilihan tidak valid")
                input("\nTekan Enter untuk kembali...")
                continue


if __name__ == "__main__":
    main()
