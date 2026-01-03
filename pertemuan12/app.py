def merge_sort(arr):
    if len(arr) > 1:
        # 1. Bagi array menjadi dua bagian
        mid = len(arr) // 2
        left = arr[:mid]
        right = arr[mid:]

        # 2. Rekursif pada masing-masing bagian
        merge_sort(left)
        merge_sort(right)

        # 3. Gabungkan dua bagian
        i = j = k = 0

        # Bandingkan dan susun
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1

        # Salin sisa elemen
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1

# Contoh penggunaan
data = [38, 27, 43, 3, 9, 82, 10]
merge_sort(data)
print("Hasil pengurutan:", data)