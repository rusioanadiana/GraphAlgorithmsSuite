import unittest
from domain.graph import Graph


class TestGraphBasics(unittest.TestCase):
    def setUp(self):
        self.g = Graph(directed=True, weighted=False)
        for v in ("A", "B", "C"):
            self.g.add_vertex(v)
        self.g.add_edge("A", "B")

    def test_add_vertex(self):
        with self.assertRaises(ValueError):
            self.g.add_vertex("A")

    def test_is_edge(self):
        self.assertTrue(self.g.is_edge("A", "B"))
        self.assertFalse(self.g.is_edge("B", "A"))

    def test_neighbors(self):
        self.assertEqual(list(self.g.neighbors("A")), ["B"])
        self.assertEqual(list(self.g.neighbors("C")), [])

    def test_inbound_neighbors(self):
        self.assertEqual(sorted(list(self.g.inbound_neighbors("B"))), ["A"])
        self.assertEqual(sorted(list(self.g.inbound_neighbors("A"))), [])

    def test_remove_edge(self):
        self.g.remove_edge("A", "B")
        self.assertFalse(self.g.is_edge("A", "B"))
        self.assertEqual(self.g.get_e(), 0)

    def test_remove_vertex(self):
        self.g.remove_vertex("B")
        self.assertNotIn("B", self.g.get_vertices())
        self.assertEqual(self.g.get_e(), 0)
        self.assertEqual(self.g.get_v(), 2)

    def test_get_v_e_counts(self):
        self.assertEqual(self.g.get_v(), 3)
        self.assertEqual(self.g.get_e(), 1)

    def test_self_loop_not_allowed(self):
        with self.assertRaises(ValueError):
            self.g.add_edge("A", "A")



class TestUndirectedWeighted(unittest.TestCase):
    def setUp(self):
        self.g = Graph(directed=False, weighted=True)
        self.g.add_vertex(1)
        self.g.add_vertex(2)
        self.g.add_edge(1, 2, 7)

    def test_edges_and_weights(self):
        self.assertIn(2, list(self.g.neighbors(1)))
        self.assertIn(1, list(self.g.neighbors(2)))
        self.assertEqual(self.g.get_weight(1, 2), 7)
        self.assertEqual(self.g.get_weight(2, 1), 7)
        self.assertEqual(self.g.get_e(), 1)

    def test_remove_edge(self):
        self.g.remove_edge(1, 2)
        with self.assertRaises(ValueError):
            self.g.get_weight(1, 2)
        with self.assertRaises(ValueError):
            self.g.get_weight(2, 1)

    def test_remove_vertex(self):
        self.g.remove_vertex(2)
        with self.assertRaises(ValueError):
            self.g.get_weight(1, 2)



class TestGraphModeChanges(unittest.TestCase):
    def test_change_if_directed(self):
        g = Graph(directed=True, weighted=True)
        g.add_vertex("X")
        g.add_vertex("Y")
        g.add_edge("X", "Y", 5)
        g.change_if_directed(False)
        self.assertTrue(g.is_edge("Y", "X"))
        self.assertEqual(g.get_weight("Y", "X"), 5)

    def test_change_if_weighted_initializes_weights(self):
        g = Graph(directed=True, weighted=False)
        g.add_vertex("a")
        g.add_vertex("b")
        g.add_edge("a", "b")
        g.change_if_weighted(True)
        self.assertEqual(g.get_weight("a", "b"), 0)

    def test_change_if_weighted(self):
        g = Graph(directed=False, weighted=False)
        g.add_vertex("a")
        g.add_vertex("b")
        g.add_edge("a", "b")
        g.change_if_weighted(True)
        g.set_weight("a", "b", 11)
        self.assertEqual(g.get_weight("a", "b"), 11)
        self.assertEqual(g.get_weight("b", "a"), 11)



if __name__ == "__main__":
    unittest.main()
