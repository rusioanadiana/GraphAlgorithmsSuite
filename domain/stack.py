class Stack:
    """
    LIFO stack for algorithms.
    Supports push, pop, peek, is_empty and len operations.
    """

    def __init__(self):
        self.data = []


    def push(self, item):
        """
        Pushes an element onto the stack.
        """
        self.data.append(item)


    def pop(self):
        """
        Removes and return the top of the stack.
        """
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.data.pop()


    def peek(self):
        """
        Returns the top element without removing it.
        """
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.data[-1]


    def is_empty(self):
        """
        Returns True if the stack is empty.
        """
        return len(self.data) == 0


    def __len__(self):
        """
        Returns the number of elements in the stack.
        """
        return len(self.data)

