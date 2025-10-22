import unittest
from domain.graph import Graph
from utils.eulerian import is_eulerian, find_eulerian_circuit

class TestEulerian(unittest.TestCase):
    def test_no_edges(self):
        g = Graph(directed=False)
        for v in ("A","B","C"):
            g.add_vertex(v)
        self.assertTrue(is_eulerian(g))
        self.assertEqual(find_eulerian_circuit(g), [])


    def test_is_eulerian(self):
        g = Graph(directed=False)
        for v in ("A","B","C"):
            g.add_vertex(v)
        g.add_edge("A","B")
        g.add_edge("B","C")
        g.add_edge("C","A")
        self.assertTrue(is_eulerian(g))
        circuit = find_eulerian_circuit(g)
        self.assertEqual(len(circuit), g.get_e() + 1)
        self.assertEqual(circuit[0], circuit[-1])


    def test_not_eulerian(self):
        g = Graph(directed=False)
        for v in ("A","B","C"):
            g.add_vertex(v)
        g.add_edge("A","B")
        g.add_edge("B","C")
        self.assertFalse(is_eulerian(g))
        self.assertEqual(find_eulerian_circuit(g), [])


if __name__ == "__main__":
    unittest.main()
