

def tambah(a,b):
    return a+b

jumlah1 = tambah(10, 5)
print(jumlah1)

def refTambah(n):
    if n == 1:
        return n
    else:
        return refTambah(n-1)

