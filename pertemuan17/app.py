class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

root = Node(10)
root.left = Node(5)
root.right = Node(15)

def preorder(node):
    if node:
        print(node.value, end=" ")
        preorder(node.left)
        preorder(node.right)

# print("PREORDER", end="\n")
# preorder(root)
# print("\n")


def inorder(node):
    if node:
        inorder(node.left)
        print(node.value, end=" ")
        inorder(node.right)
        
# print("INORDER", end="\n")
# inorder(root)
# print("\n")

def postorder(node):
    if node:
        postorder(node.left)
        postorder(node.right)
        print(node.value, end=" ")


# print("POSTORDER", end="\n")
# postorder(root)
# print("\n")




def search_recursive(node, target):
    if node is None:
        return None
    if target == node.value:
        return node
    elif target < node.value:
        return search_recursive(node.left, target)
    else:
        return search_recursive(node.right, target)

# hasil = search_recursive(rootSearch, 15)
# if hasil:
#     print("Ditemukan:", hasil.value)
# else:
#     print("Tidak ditemukan")








def search_iterative(node, target):
    current = node
    while current:
        if target == current.value:
            return current
        elif target < current.value:
            current = current.left
        else:
            current = current.right
    return None        

# Contoh penggunaan search_iterative
# hasil_iter = search_iterative(rootSearch, 5)
# if hasil_iter:
#     print("Ditemukan (iteratif):", hasil_iter.value)
# else:
#     print("Tidak ditemukan (iteratif)")



rootSearch = Node(10)
rootSearch.left = Node(5)
rootSearch.right = Node(15)

def search_bt(node, target):
    if node is None:
        return None
    if node.value == target:
        return node
    left = search_bt(node.left, target)
    if left:
        return left
    return search_bt(node.right, target)

# Contoh penggunaan search_bt
hasil_bt = search_bt(rootSearch, 15)
if hasil_bt:
    print("Ditemukan (BT):", hasil_bt.value)
else:
    print("Tidak ditemukan (BT)")
