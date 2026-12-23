class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, data):
        self.items.append(data)

    def dequeue(self):
        if self.items:
            return self.items.pop(0)
        return None

    def peek(self):
        if self.items:
            return self.items[0]
        return None

    def display(self):
        return self.items

    def clear(self):
        self.items.clear()