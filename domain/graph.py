class Graph:

    def __init__(self, directed = True, weighted = False):  #Theta(1)
        """
        Creates a new empty graph.
        """
        self.adj_list = {}
        self.directed = directed
        self.weighted = weighted
        self.weights = {} if weighted else None


    def add_vertex(self, vertex: int|str) -> None:   #Θ(1) (dictionary lookup and insertion are constant time on average)
        """
        Adds a vertex to the graph.
        :param vertex: int/str
        :return: None
        """
        if vertex not in self.adj_list:
            self.adj_list[vertex] = []
        else:
            raise ValueError("Vertex already exists")


    #Theta(deg(start vertex)) + (if undirected then Theta(deg(end vertex)) else 0)
    #- all other operations are Theta(1)
    def add_edge(self, start, end, weight = None):
        """
        Adds an edge to the graph.
        :param start: an initial vertex
        :param end: a terminal vertex
        :param weight: weight of the edge
        :return: None
        """
        if start not in self.adj_list:
            raise ValueError("Initial_vertex does not exist in the graph")
        if end not in self.adj_list:
            raise ValueError("Terminal_vertex does not exist in the graph")
        if start == end:
            raise ValueError("Self-loops are not allowed")
        if end not in self.adj_list[start]:  #no duplicates, no self-loops
            self.adj_list[start].append(end)
        #for undirected graph:
        if not self.directed:
            if start not in self.adj_list[end]:
                self.adj_list[end].append(start)
            if self.weighted:
                self.weights[(end, start)] = weight
        #for directed graph:
        if self.weighted:
            self.weights[(start,end)] = weight


    def remove_edge(self, start, end):     #O(d) d is the degree of the involved vertices  ( + O(1) for weights)
        """
        Removes an edge from the graph.
        :param start: an initial vertex
        :param end: a terminal vertex
        :return: None
        """
        if start in self.adj_list and end in self.adj_list[start]:
            self.adj_list[start].remove(end)
            if self.weighted and (start, end) in self.weights:
                del self.weights[(start, end)]
            #for undirected graph:
            if not self.directed:
                if start in self.adj_list[end]:
                    self.adj_list[end].remove(start)
                if self.weighted and (end, start) in self.weights:
                    del self.weights[(end, start)]
        else:
            raise ValueError("The given edge does not exist in the graph")


    def remove_vertex(self, vertex):   #O(V+E) V-number of vertices E-number of edges  ( O(1) weight cleanups)
        """
        Removes a vertex from the graph.
        :param vertex: int/str
        :return: None
        """
        if vertex not in self.adj_list:
            raise ValueError("The given vertex does not exist")
        for other_vertex in list(self.adj_list.keys()):      #remove incident edges
            if vertex in self.adj_list[other_vertex]:
                self.adj_list[other_vertex].remove(vertex)
                if self.weighted:
                    self.weights.pop((other_vertex, vertex), None)
                    if not self.directed:
                        self.weights.pop((vertex, other_vertex), None)
        for neighbor in list(self.adj_list[vertex]):
            if self.weighted:
                self.weights.pop((vertex,neighbor), None)
                if not self.directed:
                    self.weights.pop((neighbor, vertex), None)
        self.adj_list.pop(vertex)


    def get_v(self):  #Theta(1)
        """
        Gets the number of vertices.
        :return: int
        """
        count = len(self.adj_list.keys())
        return count


    def get_e(self):   #Theta(V+E)  V-number of vertices  E-number of edges
        """
        Gets the number of edges.
        :return: int
        """
        count = 0
        for vertex in self.adj_list:
            count += len(self.adj_list[vertex])
        #for undirected graph:
        if not self.directed:
            count = count // 2
        return count


    def is_edge(self, start, end):  #O(d) d-number of neighbors of the start vertex
        """
        Verifies if there is an edge between two vertices.
        :param start: an initial vertex
        :param end: a terminal vertex
        :return: Bool
        """
        if start not in self.adj_list:
            raise ValueError("Initial_vertex does not exist in the graph")
        if end not in self.adj_list:
            raise ValueError("Terminal_vertex does not exist in the graph")
        if end not in self.adj_list[start]:
            return False
        return True


    def neighbors(self, vertex: int|str):   #O(1) creating the generator, O(d) iterating through the neighbors(if the generator is used)
                                            #d-number of neighbors of the vertex
        """
        Returns a generator for the neighbors of a given vertex.
        :param vertex: int/str
        :return: generator
        """
        if vertex not in self.adj_list:  #O(1)
            raise ValueError("The given vertex does not exist")
        #return a generator
        return (neighbor for neighbor in self.adj_list[vertex])


    def inbound_neighbors(self, vertex):   #O(V*d) d-maximum number of neighbors of any vertex
        """
        Returns a generator for the inbound neighbors of a given vertex.
        :param vertex: int/str
        :return: generator
        """
        if vertex not in self.adj_list:  #O(1)
            raise ValueError("The given vertex does not exist")
        return (v for v in self.adj_list.keys() if vertex in self.adj_list[v])


    def get_vertices(self):  #O(V) V-number of vertices
        """
        Returns a list of all the vertices in the graph.
        """
        vertex_list = []
        for vertex in self.adj_list:
            vertex_list.append(vertex)
        return vertex_list
        #or more simple: return list(self.adj_list.keys())


    def change_if_directed(self, directed: bool):  # O(V + E)
        """
        Changes the graph type between directed and undirected.
        :param directed: bool (True for directed, False for undirected)
        """
        if self.directed == directed:
            return
        if not directed:
            for vertex in list(self.adj_list.keys()):
                for neighbor in list(self.adj_list[vertex]):
                    if vertex not in self.adj_list[neighbor]:
                        self.adj_list[neighbor].append(vertex)
                    if self.weighted:
                        weight = self.weights.get((vertex, neighbor), 0)
                        self.weights[(neighbor, vertex)] = weight
        self.directed = directed



    def change_if_weighted(self, weighted: bool):  # O(V + E) — reinitialize weights for all edges
        """
        Changes the graph to weighted or unweighted.
        :param weighted: bool (True for weighted, False for unweighted)
        """
        if self.weighted == weighted:
            return
        self.weighted = weighted
        if weighted:
            self.weights = {}
            for start in self.adj_list:
                for end in self.adj_list[start]:
                    self.weights[(start,end)] = 0
        else:
            self.weights = None


    def set_weight(self, start, end, weight):   #O(d)  d - degree of the start vertex
        """
        Sets the weight of an edge in a weighted graph.
        :param start: an initial vertex
        :param end: a terminal vertex
        :param weight: int
        """
        if not self.weighted:
            raise ValueError("The graph is not weighted")
        if start not in self.adj_list:
            raise ValueError("Initial_vertex does not exist in the graph")
        if end not in self.adj_list:
            raise ValueError("Terminal_vertex does not exist in the graph")
        if not self.is_edge(start,end):
            raise ValueError(f"The edge {start}->{end} does not exist")
        self.weights[(start,end)] = weight
        #For undirected graph:
        if not self.directed:
            self.weights[(end,start)] = weight


    def get_weight(self, start, end):  #O(d)  d - degree of the start vertex
        """
        Gets the weight of an edge in a weighted graph.
        :param start: an initial vertex
        :param end: a terminal vertex
        """
        if not self.weighted:
            raise ValueError("The graph is not weighted")
        if start not in self.adj_list: #O(1)
            raise ValueError("Initial_vertex does not exist in the graph")
        if end not in self.adj_list:   #O(1)
            raise ValueError("Terminal_vertex does not exist in the graph")
        if not self.is_edge(start,end):
            raise ValueError(f"The edge {start}->{end} does not exist")
        return self.weights[(start,end)]


    #BFS iterator
    def bfs_iterator(self, start_vertex):  #Theta(1) — only creates and returns an iterator
        """
        Creates an interator that iterates through all the vertices reachable starting from the given vertex using BFS.
        :param start_vertex: an initial vertex
        """
        from utils.bfs_iterator import BFSIterator  #to avoid circular imports
        return BFSIterator(self, start_vertex)


    #DFS iterator
    def dfs_iterator(self, start_vertex):   #Theta(1) — only creates and returns an iterator
        """
        Creates an interator that iterates through all the vertices reachable starting from the given vertex using DFS.
        :param start_vertex: an initial vertex
        """
        from utils.dfs_iterator import DFSIterator
        return DFSIterator(self, start_vertex)


    def display(self): # Theta(V + E) — prints the full adjacency list
        """
        Prints the graph using the adjacency list.
        """
        for vertex, neighbors in self.adj_list.items():
            print(f"{vertex} -> {neighbors}")



    def __str__(self):   #O(V*logV + E*log(d))  d- avg degree
        """
        Prints the graph in the specified format:
        - First line: "directed unweighted"
        - Then on a new line each edge as (initial_vertex terminal_vertex) or just the vertex itself if it has no neighbors
        """
        header = ("directed" if self.directed else "undirected") + " " + ("weighted" if self.weighted else "unweighted")
        output = [header]
        def _key(x):
            return str(x)
        for vertex in sorted(self.adj_list, key=_key):
            neighs = sorted(self.adj_list[vertex], key=_key)
            if neighs:
                for neighbor in neighs:
                    if self.directed or _key(vertex) < _key(neighbor):
                        if self.weighted:
                            w = self.weights.get((vertex, neighbor))
                            output.append(f"{vertex} {neighbor} {w}")
                        else:
                            output.append(f"{vertex} {neighbor}")
            else:
                output.append(f"{vertex}")
        return "\n".join(output)


    @staticmethod
    def create_from_file(filename: str):    # O(V + E)
        """
        Creates a graph with the data read from a file.
        :param filename: file
        """
        with open(filename, 'r') as file:      #with - automatically closes the file
            lines = [line.strip() for line in file if line.strip()]

        graph_type = lines[0].lower().split()
        if len(graph_type) != 2:
            raise ValueError("First line must specify if the graph is 'directed/undirected' and if it is 'weighted/unweighted'.")
        directed = graph_type[0] == "directed"
        weighted = graph_type[1] == "weighted"
        graph = Graph(directed = directed, weighted = weighted)

        for line in lines[1:]:
            p = line.split()
            if len(p) == 1:
                graph.add_vertex(p[0])
            elif len(p) == 2:
                #unweighted graph
                start, end = p[0], p[1]
                if start not in graph.adj_list:
                    graph.add_vertex(start)
                if end not in graph.adj_list:
                    graph.add_vertex(end)
                graph.add_edge(start, end)
            elif len(p) == 3:
                #weighted graph
                start, end, weight_str = p
                weight = int(weight_str)
                for v in (start, end):
                    if v not in graph.adj_list:
                        graph.add_vertex(v)
                graph.add_edge(start, end, weight)
            else:
                raise ValueError(f"Invalid line format: '{line}'")
        return graph


