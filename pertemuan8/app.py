import time

class SearchTechniques:

    @staticmethod
    def linear_search(arr, target):
        """ Linear Search dengan waktu eksekusi """
        start_time = time.time()
        comparisons = 0

        for i in range(len(arr)):
            comparisons += 1
            if arr[i] == target:
                end_time = time.time()
                return i, comparisons, end_time - start_time
        
        end_time = time.time()
        return -1, comparisons, end_time - start_time
    
    @staticmethod
    def binary_search(arr, target):
        """ Binary Search dengan waktu eksekusi """
        start_time = time.time()
        comparisons = 0
        print(f"START BINARY {start_time:0.6f}")

        low = 0
        high = len(arr) - 1

        while low <= high:
            mid = (low + high) // 2
            comparisons += 1

            if arr[mid] == target:
                end_time = time.time()
                print(f"END BINARY {end_time:0.6f}")
                return mid, comparisons, (end_time - start_time)
            elif arr[mid] < target:
                low = mid + 1
            else:
                high = mid - 1

        end_time = time.time()        
        print(f"END BINARY {end_time:0.6f}")
        return -1, comparisons, (end_time - start_time)

    @staticmethod
    def builtin_search(arr, target):
        """ Built-in Search dengan waktu eksekusi """
        start_time = time.time()
        comparisons = 0

        try:
            index = arr.index(target)
            end_time = time.time()
            return index, 0, end_time - start_time
        except ValueError:
            end_time = time.time()
            return -1, 0, end_time - start_time
        
def main_advanced():
    print("=== ADVANCED SEARCH PROGRAM ===")

    while True:
        # Input data
        data_input = input("\nMasukan data (pisahkan dengan spasi): contoh: 1 10 21 \n>")
        if not data_input:
            break
        
        data_list = list(map(int, data_input.split()))
        target = int(input("Masukan elemen yang dicari: "))
        # data_list.sort()

        print(f"\nData :{data_list}")
        print(f"\nTarget :{target}")
        print(f"\nJumlah data :{len(data_list)}")

        # Linear Search
        print("\n" + "="*50)
        print("LINEAR SEARCH")
        linear_result, linear_comp, linear_time = SearchTechniques.linear_search(data_list, target)
        if linear_result != -1:
            print(f"✅ Ditemukan di index: {linear_result}")
        else:
            print(f"❌ Tidak ditemukan")
        print(f"Perbandingan: {linear_comp}")
        print(f"Waktu: {linear_time:.6f} detik")

        # Binary Search
        print("\n" + "="*50)
        print("BINARY SEARCH")
        binary_result, binary_comp, binary_time = SearchTechniques.binary_search(data_list, target)
        if binary_result != -1:
            print(f"✅ Ditemukan di index: {binary_result}")
        else:
            print(f"❌ Tidak ditemukan")
        print(f"Perbandingan: {binary_comp}")
        print(f"Waktu: {binary_time:.6f} detik")

        
        # Built-in Search
        print("\n" + "="*50)
        print("BUILT-IN SEARCH")
        builtin_result, builtin_comp, builtin_time = SearchTechniques.builtin_search(data_list, target)
        if builtin_result != -1:
            print(f"✅ Ditemukan di index: {builtin_result}")
        else:
            print(f"❌ Tidak ditemukan")
        print(f"Perbandingan: {builtin_comp}")
        print(f"Waktu: {builtin_time:.6f} detik")

        # PERBANDINGAN
        print("\n" + "="*50)
        print("PERBANDINGAN WAKTU:")
        print(f"Linear Search: {linear_time:.12f} detik")
        print(f"Binary Search: {binary_time:.12f} detik")
        print(f"Build-in Search: {builtin_time:.12f} detik")

        print(time.time())

        # Coba lagi?
        again = input("\n Coba lagi? (Y/N):").lower()
        if again != 'y':
            break




if __name__ == "__main__":
    main_advanced()