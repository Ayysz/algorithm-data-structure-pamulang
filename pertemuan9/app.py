import random

def binary_search_iter(arr, target):

    #! Mengantisipasi array tidak terurut
    #arr.sort()

    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid  # Ketemu
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1  # Tidak ketemu

def binary_search_recur(arr, target, low, high):
    if low > high:
        return -1  # Basis rekursi: tidak ketemu

    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recur(arr, target, mid + 1, high)
    else:
        return binary_search_recur(arr, target, low, mid - 1)

# Contoh penggunaan
# arr = [2, 4, 7, 10, 15, 20, 25]
arr = [2, 88, 23, 10, 15, 20, 25] # array tidak urut

# ! antisipasi array tidak urut dengan 
arr.sort()

search = random.choice(arr)
res = binary_search_recur(arr, search, 0, len(arr) - 1)
# res = binary_search_iter(arr, search)
if res == -1 :
    print(f"Tidak ditemukan nilai {search}")
else:
    print(f"Ditemukan nilai {search}") 
    