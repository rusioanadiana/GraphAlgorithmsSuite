import unittest
from domain.graph import Graph
from utils.vertex_cover import minimum_vertex_cover

class TestVertexCover(unittest.TestCase):
    def test_path_graph(self):
        g = Graph(directed=False)
        for v in ("A","B","C","D"):
            g.add_vertex(v)
        g.add_edge("A","B")
        g.add_edge("B","C")
        g.add_edge("C","D")
        cover = set(minimum_vertex_cover(g))
        self.assertTrue({"B","C"}.issubset(cover) or {"A","C"}.issubset(cover) or {"B","D"}.issubset(cover))


    def test_triangle(self):
        g = Graph(directed=False)
        for v in ("A","B","C"):
            g.add_vertex(v)
        g.add_edge("A","B")
        g.add_edge("B","C")
        g.add_edge("C","A")
        cover = set(minimum_vertex_cover(g))
        self.assertGreaterEqual(len(cover), 2)


    def test_requires_undirected(self):
        g = Graph(directed=True)
        g.add_vertex("A"); g.add_vertex("B")
        g.add_edge("A","B")
        with self.assertRaises(ValueError):
            minimum_vertex_cover(g)


if __name__ == "__main__":
    unittest.main()
