import unittest
from domain.graph import Graph
from utils.uniform_cost_search import uniform_cost_search

class TestUCS(unittest.TestCase):
    def setUp(self):
        self.g = Graph(directed=False, weighted=True)
        for v in ("A","B","C","D"):
            self.g.add_vertex(v)
        self.g.add_edge("A","B",1)
        self.g.add_edge("B","C",2)
        self.g.add_edge("A","C",5)
        self.g.add_edge("C","D",1)


    def test_path_and_cost(self):
        cost, path, t, steps = uniform_cost_search(self.g, "A", "D")
        self.assertEqual(cost, 1+2+1)
        self.assertEqual(path[0], "A")
        self.assertEqual(path[-1], "D")


    def test_start_equals_end(self):
        cost, path, *_ = uniform_cost_search(self.g, "A", "A")
        self.assertEqual(cost, 0)
        self.assertEqual(path, ["A"])


if __name__ == "__main__":
    unittest.main()
