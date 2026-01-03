def partition(arr, low, high):
    # Pivot dipilih sebagai elemen terakhir
    pivot = arr[high]
    i = low - 1  # posisi untuk elemen lebih kecil dari pivot

    for j in range(low, high):
        # Jika elemen lebih kecil dari pivot, tukar posisi
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # Letakkan pivot di posisi yang benar (di tengah)
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1  # kembalikan posisi pivot setelah partition


def quick_sort(arr, low, high):
    if low < high:
        # Partition: proses pembagian array berdasarkan pivot
        pi = partition(arr, low, high)

        # Rekursif ke kiri dan kanan pivot
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)


# Contoh penggunaan
data = [10, 7, 8, 9, 1, 5]
print("Data sebelum Quick Sort:", data)

quick_sort(data, 0, len(data) - 1)

print("Data setelah Quick Sort :", data)