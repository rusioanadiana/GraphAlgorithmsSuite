def minimum_vertex_cover(graph):
    """
    Approximates the minimum vertex cover on an undirected graph using a greedy heuristic:
    repeatedly pick the vertex with the highest current degree and remove its incident edges.
    :param graph: Graph object
    :return: set of vertices in the cover
    """
    if graph.directed:
        raise ValueError("Graph must be undirected")
    copy = {vertex: set(graph.neighbors(vertex)) for vertex in graph.get_vertices()}
    cover = set()
    while any(copy[v] for v in copy):
        vertex = max(copy, key=lambda v: (len(copy[v]), str(v)))
        cover.add(vertex)
        for neighbor in copy[vertex]:
            copy[neighbor].discard(vertex)
        copy[vertex].clear()
    return cover

#Complexity: O(V**2 + E)
# -copying graph O(V+E)
# -picking max-degree vertex O(V**2) total in worst case
# -removing edges O(E)
