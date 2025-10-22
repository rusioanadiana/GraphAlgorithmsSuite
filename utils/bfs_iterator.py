from domain.queue import Queue

class BFSIterator:
    """
    Breadth-First Search iterator over a graph.
    """

    def __init__(self, graph, start_vertex):  #Theta(1) — only initialization and constant-time operations
        if start_vertex not in graph.adj_list:
            raise ValueError("Start vertex not in graph")
        self.graph = graph
        self.visited = set()
        self.queue = Queue()
        self.queue.add(start_vertex)
        self.distance = {start_vertex: 0}  #start_vertex has distance 0
        self.current = None  #used get_path_length()


    def __iter__(self):  #Theta(1)
        return self


    #Total BFS traversal: O(V + E)
    #Each individual next() -> amortized O(1)
    def __next__(self):
        while not self.queue.is_empty():
            current = self.queue.remove()
            if current not in self.visited:
                self.visited.add(current)
                self.current = current
                for neighbor in self.graph.neighbors(current):
                    if neighbor not in self.visited and neighbor not in self.distance:
                        self.queue.add(neighbor)
                        self.distance[neighbor] = self.distance[current] + 1
                return current, self.distance[current]
        raise StopIteration  #queue is empty


    def get_path_length(self):  #Theta(1)
        """
        Returns the path length from the initial vertex to the current vertex.
        """
        if self.current is None:
            raise RuntimeError("Iterator has not started yet")
        return self.distance[self.current]

