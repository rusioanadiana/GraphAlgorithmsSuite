import unittest
from domain.stack import Stack

class TestStack(unittest.TestCase):
    def test_push_and_pop(self):
        s = Stack()
        s.push("A")
        s.push("B")
        s.push("C")
        self.assertEqual(s.pop(), "C")
        self.assertEqual(s.pop(), "B")
        self.assertEqual(s.pop(), "A")
        self.assertTrue(s.is_empty())


    def test_peek_does_not_remove(self):
        s = Stack()
        s.push(5)
        s.push(10)
        self.assertEqual(s.peek(), 10)
        self.assertEqual(len(s), 2)


    def test_pop_on_empty_raises(self):
        s = Stack()
        with self.assertRaises(IndexError):
            s.pop()


    def test_peek_on_empty_raises(self):
        s = Stack()
        with self.assertRaises(IndexError):
            s.peek()


if __name__ == "__main__":
    unittest.main()
