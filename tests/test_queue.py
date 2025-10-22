import unittest
from domain.queue import Queue

class TestQueue(unittest.TestCase):
    def test_add_and_remove(self):
        q = Queue()
        q.add("A")
        q.add("B")
        q.add("C")
        self.assertFalse(q.is_empty())
        self.assertEqual(q.remove(), "A")
        self.assertEqual(q.remove(), "B")
        self.assertEqual(q.remove(), "C")
        self.assertTrue(q.is_empty())


    def test_remove_on_empty_raises(self):
        q = Queue()
        with self.assertRaises(IndexError):
            q.remove()


    def test_peek_and_len(self):
        q = Queue()
        q.add(10)
        q.add(20)
        self.assertEqual(len(q), 2)
        self.assertEqual(q.peek(), 10)
        self.assertEqual(len(q), 2)
        self.assertEqual(q.remove(), 10)
        self.assertEqual(q.peek(), 20)


if __name__ == "__main__":
    unittest.main()
