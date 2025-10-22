import unittest
from utils.tree_reconstruction import build_tree

class TestTreeReconstruction(unittest.TestCase):
    def test_basic(self):
        preorder = ["A","B","D","E","C","F"]
        inorder  = ["D","B","E","A","F","C"]
        tree = {}
        build_tree(tree, preorder, inorder)
        self.assertEqual(tree["A"], ["B","C"])
        self.assertEqual(tree["B"], ["D","E"])
        self.assertEqual(tree["C"], ["F", None])
        self.assertEqual(tree["D"], [None, None])


    def test_empty(self):
        tree = {}
        build_tree(tree, [], [])
        self.assertEqual(tree, {})


    def test_invalid(self):
        tree = {}
        with self.assertRaises(ValueError):
            build_tree(tree, ["A","B"], ["B"])


if __name__ == "__main__":
    unittest.main()
