import random

def guess_number():
    """Game tebak angka rekursi"""
    print("\n" + "*"*40)
    print("         GAME TEBAK ANGKA")
    print("*"*40)

    def mulai_game(angka_rahasia, percobaan=1, max_percobaan=10):
        if percobaan > max_percobaan:
            print(f"❌ Game Over Kesempatan Anda Habis.")
            print(f"💡 Angka yang benar adalah: {angka_rahasia}")
            return false

        print(f"\n🎯 Percobaan ke-{percobaan} dari {max_percobaan}")

        try:
            tebakan = int(input("Tebak angka (1-100): "))
        except ValueError:
            print(f"❌ Input harus angka!")
            return mulai_game(angka_rahasia, percobaan, max_percobaan)
        
        if tebakan < 1 or tebakan > 100:
            print(f"❌ Angka harus antara 1-100!")
            return mulai_game(angka_rahasia, percobaan, max_percobaan)

        if tebakan == angka_rahasia:
            print(f"🎉 SELAMAT! Tebakan benar!")
            print(f"⭐ Berhasil dalam {percobaan} percobaan")
            return True
        elif tebakan < angka_rahasia:
            print("📈Angka terlalu kecil coba lagi.")
        else:
            print("📉 Angka terlalu besar coba lagi.")
        
        # Beri hint setiap 3 percobaan
        if percobaan % 3 == 0:
            hint = "GENAP" if angka_rahasia % 2 == 0 else "GANJIL"

            print(f"💡 Hint: Angka rahasia adalah {hint}")
        
        return mulai_game(angka_rahasia, percobaan + 1, max_percobaan)
    
    # Main game loop
    def main_loop():
        base_percobaan = 10
        angka_rahasia = random.randint(1, 100)
        print("Saya telah memilih angka antara 1-100.")
        print(f"Coba tebak dalam {base_percobaan} percobaan")

        mulai_game(angka_rahasia)

        #Tanya apakah ingin bermain lagi
        play_again = input("\nIngin bermain lagi? (y/n): ").lower()
        if play_again == 'y':
            main_loop()
        else:
            print("Terima kasih telah bermain!")
    
    main_loop()

# jalankan program
if __name__ == "__main__":
    guess_number()