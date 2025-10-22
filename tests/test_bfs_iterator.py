import unittest
from domain.graph import Graph
from utils.bfs_iterator import BFSIterator

class TestBFSIterator(unittest.TestCase):
    def setUp(self):
        self.g = Graph(directed=False)
        for vertex in ("A", "B", "C", "D"):
            self.g.add_vertex(vertex)
        self.g.add_edge("A", "B")
        self.g.add_edge("A", "C")
        self.g.add_edge("B", "D")


    def test_order_and_distance(self):
        bfs = BFSIterator(self.g, "A")
        result = list(bfs)
        vertices = [v for v, _ in result]
        distances = dict(result)
        self.assertEqual(distances["A"], 0)
        self.assertEqual(distances["B"], 1)
        self.assertEqual(distances["C"], 1)
        self.assertEqual(distances["D"], 2)
        self.assertEqual(set(vertices), {"A", "B", "C", "D"})


    def test_invalid_start_vertex_raises(self):
        with self.assertRaises(ValueError):
            BFSIterator(self.g, "Z")


if __name__ == "__main__":
    unittest.main()
