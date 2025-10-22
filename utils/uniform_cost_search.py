from domain.binaryheap import MinHeap
from time import perf_counter


def uniform_cost_search(graph, start_vertex, end_vertex):
    """
    Uniform Cost Search (UCS) - finds the least-cost path between two vertices
    in a weighted graph.
    Assumes non-negative edge weights.
    """
    if not graph.weighted:
        raise ValueError("Uniform Cost Search requires a weighted graph")
    if start_vertex not in graph.adj_list or end_vertex not in graph.adj_list:
        return None, [], 0.0, {"g.cost": 0, "pq.push": 0, "pq.pop": 0}

    visited = set()
    previous = {}
    current_cost = {start_vertex: 0}
    steps = {"g.cost": 0, "pq.push": 0, "pq.pop": 0}
    pq = MinHeap()
    pq.push(0, start_vertex)  #priority = current_cost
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
            steps["g.cost"] += 1
            edge_cost = graph.get_weight(current, neighbor)
            new_cost = current_cost[current] + edge_cost    #new_cost = cost to get to current + cost to go to neighbor
            if neighbor not in current_cost or new_cost < current_cost[neighbor]:
                current_cost[neighbor] = new_cost
                previous[neighbor] = current
                pq.push(new_cost, neighbor)
                steps["pq.push"] += 1
    end_time = perf_counter()
    elapsed_ms = round((end_time - start_time) * 1000, 3) #how long the algorithm took to run, in milliseconds, precision 3

    #reconstruct path
    path = []
    node = end_vertex
    while node != start_vertex:
        path.append(node)
        node = previous.get(node)
        if node is None:
            return None, [], elapsed_ms, steps
    path.append(start_vertex)
    path.reverse()
    return current_cost[end_vertex], path, elapsed_ms, steps

#Time complexity: O((V + E) · log V)
#- V heap pops, each O(log V)
#- up to E pushes, each O(log V)
#- cost tracking and weight access are O(1)

