import unittest
from domain.graph import Graph
from utils.dfs_iterator import DFSIterator

class TestDFSIterator(unittest.TestCase):
    def setUp(self):
        self.g = Graph(directed=False)
        for v in ("A", "B", "C", "D"):
            self.g.add_vertex(v)
        self.g.add_edge("A", "B")
        self.g.add_edge("A", "C")
        self.g.add_edge("B", "D")


    def test_dfs_covers_all_and_depths(self):
        dfs = DFSIterator(self.g, "A")
        result = list(dfs)
        vertices = {v for v, _ in result}
        depths = dict(result)
        self.assertEqual(vertices, {"A", "B", "C", "D"})
        self.assertEqual(depths["A"], 0)
        self.assertEqual(depths["B"], 1)
        self.assertEqual(depths["C"], 1)
        self.assertEqual(depths["D"], 2)


    def test_invalid_start(self):
        with self.assertRaises(ValueError):
            DFSIterator(self.g, "Z")


    def test_get_path_length(self):
        dfs = DFSIterator(self.g, "A")
        v, d = next(dfs)
        self.assertEqual(v, "A")
        self.assertEqual(dfs.get_path_length(), 0)


if __name__ == "__main__":
    unittest.main()
