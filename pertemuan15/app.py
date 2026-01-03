import time

def nativeStack():
    stack = []
    stack.append(30)  # masukin angka 10
    stack.append(40)  # masukin angka 20
    print(stack.pop())  # ngambil angka 20, karena dia yang terakhir masuk
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        else:
            return None  # atau raise error

    def peek(self):
        if not self.is_empty():
            return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)
        
        
        
        
def classStack():
    stack = Stack()
    stack.push(30)  # masukin angka 30
    stack.push(40)  # masukin angka 40
    print(stack.pop())  # ngambil angka 40, karena dia yang terakhir masuk
    print(stack.peek())  # lihat angka 30, karena dia yang terakhir sekarang
    
def compare_time():
    # Mengukur waktu untuk nativeStack
    start_time = time.perf_counter()
    nativeStack()
    end_time = time.perf_counter()
    print(f"Waktu eksekusi nativeStack: {(end_time - start_time):.9f} detik")

    # Mengukur waktu untuk classStack
    start_time = time.perf_counter()
    classStack()
    end_time = time.perf_counter()
    print(f"Waktu eksekusi classStack: {(end_time - start_time):.9f} detik")

compare_time()