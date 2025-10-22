import unittest
from domain.graph import Graph
from utils.prim import prim_mst, compute_height

class TestPrim(unittest.TestCase):
    def setUp(self):
        self.g = Graph(directed=False, weighted=True)
        for v in ("A","B","C","D"):
            self.g.add_vertex(v)
        self.g.add_edge("A","B",1)
        self.g.add_edge("B","C",2)
        self.g.add_edge("A","C",3)
        self.g.add_edge("C","D",4)


    def test_mst_edges_and_height(self):
        mst = prim_mst(self.g, "A")
        self.assertEqual(mst.get_e(), 3)
        h = compute_height(mst, "A")
        self.assertTrue(h >= 2)


    def test_requires_weighted_undirected(self):
        g2 = Graph(directed=True, weighted=True)
        g2.add_vertex("A"); g2.add_vertex("B")
        g2.add_edge("A","B",1)
        with self.assertRaises(ValueError):
            prim_mst(g2, "A")
        g3 = Graph(directed=False, weighted=False)
        g3.add_vertex("A"); g3.add_vertex("B")
        g3.add_edge("A","B")
        with self.assertRaises(ValueError):
            prim_mst(g3, "A")


if __name__ == "__main__":
    unittest.main()
