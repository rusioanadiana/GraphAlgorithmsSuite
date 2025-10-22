class MinHeap:
    """
    A simple Min-Heap (binary heap) based on a list of (priority, item) tuples.
    Supports push, pop, peek and is_empty operations.
    """

    def __init__(self):
        self.data = []


    def push(self, priority, item):
        """
        Inserts a new element into the heap.
        """
        self.data.append((priority, item))
        self.bubble_up(len(self.data) - 1)


    def pop(self):
        """
        Removes and return the element with the smallest priority.
        """
        if self.is_empty():
            raise IndexError("Heap is empty")
        self.swap(0, len(self.data) - 1)
        min_item = self.data.pop()
        self.bubble_down(0)
        return min_item


    def peek(self):
        """
        Returns the minimum element without removing it.
        """
        if self.is_empty():
            raise IndexError("Heap is empty")
        return self.data[0]


    def is_empty(self):
        """
        Returns True if the heap is empty.
        """
        return len(self.data) == 0
    
    
    def __len__(self):
        """
        Returns number of elements in the heap.
        """
        return len(self.data)


    def bubble_up(self, index):
        parent = (index - 1) // 2
        if index > 0 and self.data[index][0] < self.data[parent][0]:
            # self.data[index], self.data[parent] = self.data[parent], self.data[index]
            self.swap(index, parent)
            self.bubble_up(parent)


    def bubble_down(self, index):
        left = 2 * index + 1
        right = 2 * index + 2
        smallest = index
        if left < len(self.data) and self.data[left][0] < self.data[smallest][0]:
            smallest = left
        if right < len(self.data) and self.data[right][0] < self.data[smallest][0]:
            smallest = right
        if smallest != index:
            self.swap(index, smallest)
            self.bubble_down(smallest)


    def swap(self, i, j):
        self.data[i], self.data[j] = self.data[j], self.data[i]
