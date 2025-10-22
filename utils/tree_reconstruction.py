def build_tree(tree: dict, preorder: list, inorder: list):
    """
    Reconstructs a binary tree from preorder and inorder traversals.
    Fills 'tree' as: node -> [left_child, right_child]
    Assumes all node labels are unique.
    """
    if len(preorder) != len(inorder):
        raise ValueError("Traversals must have the same length")
    if not preorder:
        return
    root = preorder[0]
    root_index = inorder.index(root)
    left_inorder = inorder[:root_index]
    right_inorder = inorder[root_index + 1:]
    left_preorder = preorder[1:1 + len(left_inorder)]
    right_preorder = preorder[1 + len(left_inorder):]
    left_child = left_preorder[0] if left_preorder else None
    right_child = right_preorder[0] if right_preorder else None
    tree[root] = [left_child, right_child]
    if left_preorder:
        build_tree(tree, left_preorder, left_inorder)
    if right_preorder:
        build_tree(tree, right_preorder, right_inorder)

