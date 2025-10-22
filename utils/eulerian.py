def is_eulerian(graph):
    """
    Checks if the given undirected graph is Eulerian.
    Returns True if Eulerian, False otherwise.
    """
    if graph.directed:
        return False
    for vertex in graph.get_vertices():
        if len(list(graph.neighbors(vertex))) % 2 != 0:
            return False
    nonzero_vertices = [v for v in graph.get_vertices() if len(list(graph.neighbors(v))) > 0]
    if not nonzero_vertices:   #no edges at all
        return True
    start_vertex = nonzero_vertices[0]
    visited = set()

    def dfs(v):
        visited.add(v)
        for neighbor in graph.neighbors(v):
            if neighbor not in visited:
                dfs(neighbor)

    dfs(start_vertex)
    check = { vertex for vertex in graph.get_vertices() if len(list(graph.neighbors(vertex))) > 0}  #a set of all vertices that have neighbors
    return visited == check


def find_eulerian_circuit(graph):
    """
    Finds an Eulerian circuit using Hierholzer's algorithm.
    Returns a list of vertices forming the Eulerian circuit.
    """
    if graph.directed:
        return []
    if not is_eulerian(graph):
        return []
    copy = {vertex: list(graph.adj_list[vertex]) for vertex in graph.adj_list}
    if all(len(copy[v]) == 0 for v in copy):
        return []
    start = next(v for v in copy if copy[v])  #pick the first vertex with at least one edge
    circuit = []
    stack = [start]
    while stack:
        current = stack[-1]
        if copy[current]:
            neighbor = copy[current].pop()
            copy[neighbor].remove(current)
            stack.append(neighbor)
        else:
            circuit.append(stack.pop())
    circuit.reverse()  #vertices were added in reverse order
    return circuit


