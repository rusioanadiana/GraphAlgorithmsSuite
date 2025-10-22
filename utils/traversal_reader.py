def read_traversals(filename: str):
    """
    Reads tree traversals (inorder, preorder, postorder) from a text file.
    Expected format (one traversal per line):
        inorder: A B C
        preorder: B A C
        postorder: A C B
    """
    traversals = {}
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            if ':' not in line:
                raise ValueError(f"Invalid line format: '{line}' (missing colon ':')")
            key, values = line.split(':', 1)
            traversals[key.strip().lower()] = values.strip().split()
    if not all(key in traversals for key in ('inorder', 'preorder', 'postorder')):
        raise ValueError("Missing one or more traversals")
    return traversals['inorder'], traversals['preorder'], traversals['postorder']

