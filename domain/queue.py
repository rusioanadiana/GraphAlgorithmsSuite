from collections import deque

class Queue:
    """
    FIFO queue for algorithms.
    Supports add (enqueue), remove (dequeue), is_empty, peek, len operations.
    """

    def __init__(self):
        self.data = deque()


    def add(self, item):
        """
        Enqueue.
        """
        self.data.append(item)


    def remove(self):
        """
        Dequeue and return the element.
        """
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.data.popleft()


    def peek(self):
        """
        Returns the first element without removing it.
        """
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.data[0]


    def is_empty(self):
        return len(self.data) == 0


    def __len__(self):
        return len(self.data)
