from math import sqrt
from domain.binaryheap import MinHeap
from time import perf_counter


def euclidean_distance(pos1, pos2):
    """
    Computes the Euclidean distance between two vertices using their positions.
    """
    return sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)


def greedy_best_first_search(graph, start_vertex, end_vertex, positions):
    """
    Greedy Best-First Search (GBFS) on a graph (ignoring weights).
    Heuristic: Euclidean distance to end_vertex.
    """
    visited = set()
    previous = {}  #stores the parent of each node to later reconstruct the path
    steps = {"pq.push": 0, "pq.pop": 0}
    if start_vertex not in positions or end_vertex not in positions:
        return None, [], 0.0, steps

    pq = MinHeap()
    pq.push(euclidean_distance(positions[start_vertex], positions[end_vertex]), start_vertex) #push the start into the queue, priority = distance to the end
    steps["pq.push"] += 1
    start_time = perf_counter()

    while not pq.is_empty():
        _, current = pq.pop()
        steps["pq.pop"] += 1
        if current == end_vertex:
            break
        if current in visited:
            continue
        visited.add(current)
        for neighbor in graph.neighbors(current):
            if neighbor not in positions:
                continue
            if neighbor in visited or neighbor in previous:
                continue
            previous[neighbor] = current
            pq.push(euclidean_distance(positions[neighbor], positions[end_vertex]), neighbor)
            steps["pq.push"] += 1

    end_time = perf_counter()
    elapsed_ms = round((end_time - start_time) * 1000, 3)
    if end_vertex not in previous and start_vertex != end_vertex:
        return None, [], elapsed_ms, steps

    #reconstruct path
    path = []
    node = end_vertex
    while node != start_vertex:
        path.append(node)
        node = previous.get(node)
        if node is None:
            return None, [], elapsed_ms, steps
    path.append(start_vertex)
    path.reverse()  #start -> end

    return None, path, elapsed_ms, steps   #cost = None


#Time complexity: O((V + E) · log V)
# - heuristic lookup: O(1)
# - priority queue updates: O(log V)
# - visits vertices and edges once in the worst case








