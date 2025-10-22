# Graph Algorithms Suite  
*A modular Python application implementing and exploring core graph theory algorithms - built from scratch.*

---

## Overview  
This project was developed as part of my studies in **Artificial Intelligence** at *Babeș-Bolyai University (UBB)*.  
Its main purpose is to understand how fundamental graph algorithms work internally - not by using external libraries, but by building every structure and algorithm manually.

It provides a **console-based application** that allows users to create, modify, and analyze graphs interactively.

---

## Key Features  

### Core Functionality
- Add / remove vertices and edges  
- Switch between **directed / undirected** and **weighted / unweighted** modes  
- Display graphs as **adjacency lists**

### Graph Traversals
- **Breadth-First Search (BFS)** - built on a custom Queue (using `collections.deque`)  
- **Depth-First Search (DFS)** - built on a custom Stack  

### Pathfinding Algorithms
- **Uniform Cost Search (UCS)** - Dijkstra-like least-cost path  
- **Greedy Best-First Search (GBFS)** - heuristic pathfinding with Euclidean distance  

### Graph Theory Algorithms
- **Prim’s Algorithm** - Minimum Spanning Tree + height calculation  
- **Eulerian Graph Detection** and **Hierholzer’s Algorithm** for Eulerian circuits  
- **Minimum Vertex Cover** - greedy approximation  

### Binary Tree Reconstruction
- Reconstructs binary trees from inorder and preorder traversals

---

## Project Structure  

```commandline
GraphAlgorithmsSuite/
|
|-- app.py -> Entry point (launches the console)
|
|-- domain/ -> Core data structures (Graph, Stack, Queue, MinHeap)
|
|-- utils/ -> Algorithms (BFS, DFS, UCS, GBFS, Prim, Eulerian, etc.)
|
|-- ui/ -> Console-based user interface
|
|-- data/ -> Input files (graph.txt, positions.txt, traversals.txt)
|
|__ tests/ -> Unit tests for algorithms and graph components
```

---

## Technologies  
- **Language:** Python 3.12  
- **Environment:** PyCharm   
- **Libraries Used:** Only standard Python modules (`collections.deque`, `math`, `time`, `pathlib`, `unittest`)  

---

## How to Run  

1. Make sure **Python 3.12+** is installed.  
2. Clone this repository:
   ```
   git clone https://github.com/<your-username>/GraphAlgorithmsSuite.git
   cd GraphAlgorithmsSuite
   ```
3. Run the application:
   ```
   python app.py
   ```
4. Use the console menu to explore graph algorithms interactively.

---

## Learning Outcomes  

Through this project, I learned how to:  
- Design **clean, modular Python code** using a layered architecture  
- Implement **data structures and algorithms** entirely from scratch  
- Apply theoretical graph concepts in practical code  
- Analyze **algorithmic complexity** and measure performance
- Handle errors, data input, and program flow in a structured way  

---

## Future Improvements  

- Add **graph visualization** (using Matplotlib)   
- Extend algorithm set (A*, Kruskal, Bellman-Ford, Floyd-Warshall)  
- Replace the console with a **Graphical User Interface (GUI)**  
- Add **automated unit testing** coverage for all modules  

---

## Author  

**Ioana Rus**  
Student at *Babeș-Bolyai University (UBB)* - Faculty of Mathematics and Computer Science  
Specialization: **Artificial Intelligence**  

Contact: available via GitHub profile  
Location: Cluj-Napoca, Romania  

---

## License  

This project is released under the **MIT License**.  
You are free to use, modify, and distribute this project with proper attribution.

---


