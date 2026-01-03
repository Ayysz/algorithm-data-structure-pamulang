import random
import time

# Implementasi Selection Sort
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

# Fungsi untuk membandingkan waktu eksekusi
def compare_selection_vs_sorted(size=1000):
    # Buat list acak
    data = [random.randint(0, 10000) for _ in range(size)]
    
    # Copy untuk kedua algoritma
    data1 = data.copy()
    data2 = data.copy()
    
    # Waktu Selection Sort
    start = time.time()
    selection_sort(data1)
    selection_time = time.time() - start
    
    # Waktu sorted() bawaan Python (Timsort)
    start = time.time()
    sorted(data2)
    builtin_time = time.time() - start
    
    print(f"Ukuran data: {size}")
    print(f"Selection Sort: {selection_time:.6f} detik")
    print(f"sorted() bawaan: {builtin_time:.6f} detik")


compare_selection_vs_sorted(2000)
