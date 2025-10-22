import unittest
from domain.graph import Graph
from utils.greedy_best_first_search import greedy_best_first_search

class TestGBFS(unittest.TestCase):
    def setUp(self):
        self.g = Graph(directed=False)
        for v in ("A","B","C","D"):
            self.g.add_vertex(v)
        self.g.add_edge("A","B")
        self.g.add_edge("B","C")
        self.g.add_edge("C","D")
        self.g.add_edge("A","D")
        self.pos = {"A": (0,0), "B": (1,0), "C": (2,0), "D": (0,1)}


    def test_path_exists(self):
        cost, path, t, steps = greedy_best_first_search(self.g, "A", "C", self.pos)
        self.assertIsNone(cost)
        self.assertTrue(len(path) >= 2)
        self.assertEqual(path[0], "A")
        self.assertEqual(path[-1], "C")
        self.assertIn("pq.push", steps)
        self.assertIn("pq.pop", steps)


    def test_start_equals_end(self):
        cost, path, t, steps = greedy_best_first_search(self.g, "A", "A", self.pos)
        self.assertEqual(path, ["A"])


    def test_missing_positions(self):
        pos = {"A": (0,0)}
        cost, path, t, steps = greedy_best_first_search(self.g, "A", "C", pos)
        self.assertEqual(path, [])


if __name__ == "__main__":
    unittest.main()
