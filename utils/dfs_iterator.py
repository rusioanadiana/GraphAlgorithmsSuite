from domain.stack import Stack

class DFSIterator:
    """
    Depth-First Search iterator over a graph.
    """

    def __init__(self, graph, start_vertex):   #Theta(1)
        if start_vertex not in graph.adj_list:
            raise ValueError("Start vertex not in graph")
        self.graph = graph
        self.visited = set()
        self.stack = Stack()
        self.stack.push((start_vertex, 0))
        self.distance = {start_vertex: 0}
        self.current = None


    def __iter__(self):   #Theta(1)
        return self


    #Total DFS traversal: O(V + E)
    def __next__(self):
        while not self.stack.is_empty():
            current, depth = self.stack.pop()
            if current not in self.visited:
                self.visited.add(current)
                self.distance[current] = depth
                self.current = current
                #add neighbors to the stack in reverse order
                for neighbor in reversed(list(self.graph.neighbors(current))):
                    if neighbor not in self.visited and neighbor not in self.distance:
                        self.stack.push((neighbor, depth + 1))
                        self.distance[neighbor] = depth + 1
                return current, depth
        raise StopIteration


    def get_path_length(self):   #Theta(1)
        """
        Returns the depth from the initial vertex to the current vertex.
        """
        if self.current is None:
            raise RuntimeError("Iterator has not started yet")
        return self.distance[self.current]


