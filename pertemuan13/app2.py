def selection_sort_strings(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:  # perbandingan alfabet
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]  # swap
    return arr

names = ["ammar", "ayyis", "xyenos", "budi", "brendan", "charlie", "cahya"]
# print(selection_sort_strings(names))



def selection_sort_2d(arr, key_index=1):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[j][key_index] < arr[min_idx][key_index]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

students = [
    ["Ammar", 85],
    ["Budi", 90],
    ["Citra", 75],
    ["Dewi", 88]
]

# print(selection_sort_2d(students, key_index=1))


arr = [30, 10, 20]
# i = 0, min_idx = 1 (karena 10 paling kecil)
arr[0], arr[1] = arr[1], arr[0]
print(arr)
