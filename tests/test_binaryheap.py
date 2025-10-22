import unittest
from domain.binaryheap import MinHeap

class TestMinHeap(unittest.TestCase):
    def test_push_and_pop(self):
        heap = MinHeap()
        heap.push(3, "C")
        heap.push(1, "A")
        heap.push(2, "B")
        self.assertEqual(heap.pop(), (1, "A"))
        self.assertEqual(heap.pop(), (2, "B"))
        self.assertEqual(heap.pop(), (3, "C"))
        self.assertTrue(heap.is_empty())


    def test_peek_does_not_remove(self):
        heap = MinHeap()
        heap.push(5, "X")
        self.assertEqual(heap.peek(), (5, "X"))
        self.assertEqual(len(heap), 1)


    def test_pop_on_empty_raises(self):
        heap = MinHeap()
        with self.assertRaises(IndexError):
            heap.pop()


    def test_peek_on_empty_raises(self):
        heap = MinHeap()
        with self.assertRaises(IndexError):
            heap.peek()


if __name__ == "__main__":
    unittest.main()
