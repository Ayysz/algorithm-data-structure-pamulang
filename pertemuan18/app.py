class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert_recursive(self.root, value)

    def _insert_recursive(self, node, value):
        if value < node.data:
            if node.left is None:
                node.left = Node(value)
            else:
                self._insert_recursive(node.left, value)

        elif value > node.data:
            if node.right is None:
                node.right = Node(value)
            else:
                self._insert_recursive(node.right, value)

        else:
            # nilai duplikat → diabaikan
            pass



def search(self, value):
    return self._search_recursive(self.root, value)

def _search_recursive(self, node, value):
    if node is None:
        return None
    if value == node.data:
        return node
    if value < node.data:
        return self._search_recursive(node.left, value)
    return self._search_recursive(node.right, value)    