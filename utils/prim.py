from domain.binaryheap import MinHeap
from domain.graph import Graph
from collections import deque


def prim_mst(graph, start_vertex):
    """
    Constructs a Minimum Spanning Tree (MST) of the connected component
    that contains 'start_vertex' using Prim's algorithm.
    """
    if graph.directed:
        raise ValueError("Prim requires an undirected graph")
    if not graph.weighted:
        raise ValueError("Prim requires a weighted graph")
    if start_vertex not in graph.adj_list:
        raise ValueError("Start vertex not in graph")

    visited = set()
    mst = Graph(directed=False, weighted=True)
    for vertex in graph.get_vertices():
        mst.add_vertex(vertex)
    pq = MinHeap()
    visited.add(start_vertex)
    for neighbor in graph.neighbors(start_vertex):
        weight = graph.get_weight(start_vertex, neighbor)
        pq.push(weight, (start_vertex, neighbor))

    while not pq.is_empty():
        weight, (from_vertex, to_vertex) = pq.pop()
        if to_vertex in visited:
            continue
        visited.add(to_vertex)
        mst.add_edge(from_vertex, to_vertex, weight)
        for neighbor in graph.neighbors(to_vertex):
            if neighbor not in visited:
                pq.push(graph.get_weight(to_vertex, neighbor), (to_vertex, neighbor))
    return mst

#Time complexity: O(E · log V)
#each edge can be pushed at most once
#heap operations are O(log V)


def compute_height(tree, root):
    """
    Computes the height of a tree using BFS starting from the given root.
    :param tree: Graph object representing a tree
    :param root: starting vertex from which height is calculated
    :return: height of the tree
    """
    if root not in tree.adj_list:
        raise ValueError("Root not in tree")
    visited = set()
    queue = deque([(root, 0)])   #(node, depth)
    visited.add(root)
    max_depth = 0

    while queue:
        current, depth = queue.popleft()
        max_depth = max(max_depth, depth)
        for neighbor in tree.neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, depth + 1))

    return max_depth

#Time complexity: O(V + E)
#each node is visited once -> O(V); each edge is explored once -> O(E); queue operations: O(1) each
#tree has exactly V-1 edges => O(V)
