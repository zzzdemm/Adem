class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    def __init__(self):
        self.root = None

    def insert_parent(self, data):
        if self.root is None:
            self.root = Node(data)
            return True

        return False

    def insert_child(self, parent, child, position):
        current = self._find(self.root, parent)

        if current is None:
            return False

        if position == 'left':
            if current.left is None:
                current.left = Node(child)
                return True

        elif position == 'right':
            if current.right is None:
                current.right = Node(child)
                return True

        return False

    def _find(self, current, data):
        if current is None:
            return None

        if current.data == data:
            return current

        found = self._find(current.left, data)

        if found is not None:
            return found

        return self._find(current.right, data)

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, current, result):
        if current:
            self._inorder(current.left, result)
            result.append(current.data)
            self._inorder(current.right, result)

    def preorder(self):
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, current, result):
        if current:
            result.append(current.data)
            self._preorder(current.left, result)
            self._preorder(current.right, result)

    def postorder(self):
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, current, result):
        if current:
            self._postorder(current.left, result)
            self._postorder(current.right, result)
            result.append(current.data)

    def clear(self):
        self.root = None
