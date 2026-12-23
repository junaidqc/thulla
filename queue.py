
class QueueNode:

    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:

    def __init__(self):
        self.front = None
        self.rear = None
        self.count = 0

    def enqueue(self, item):
        new_node = QueueNode(item)

        if self.is_empty():
            self.front = new_node
            self.rear = new_node

        else:
            self.rear.next = new_node
            self.rear = new_node

        self.count += 1

    def dequeue(self):
        if self.is_empty():
            return None

        removed_item = self.front.data

        self.front = self.front.next

        if self.front is None:
            self.rear = None

        self.count -= 1

        return removed_item

    def peek(self):
        if self.is_empty():
            return None

        return self.front.data

    def is_empty(self):
        return self.front is None

    def get_size(self):
        return self.count

    def display(self):
        if self.is_empty():
            print("Queue is empty.")
            return

        temp = self.front

        while temp is not None:
            print(temp.data)
            temp = temp.next
