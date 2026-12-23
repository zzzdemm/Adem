class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head

            while current.next:
                current = current.next

            current.next = new_node

    def pop(self):
        if self.head is None:
            return None

        if self.head.next is None:
            data = self.head.data
            self.head = None
            return data

        current = self.head

        while current.next.next:
            current = current.next

        data = current.next.data
        current.next = None

        return data

    def peek(self):
        if self.head is None:
            return None

        current = self.head

        while current.next:
            current = current.next

        return current.data

    def clear(self):
        self.head = None

    def display(self):
        values = []
        current = self.head

        while current:
            values.append(current.data)
            current = current.next

        return values