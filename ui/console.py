from pathlib import Path
from domain.graph import Graph
from utils.uniform_cost_search import uniform_cost_search
from utils.greedy_best_first_search import greedy_best_first_search
from utils.position_reader import read_positions
from utils.prim import prim_mst, compute_height
from utils.traversal_reader import read_traversals
from utils.tree_reconstruction import build_tree
from utils.eulerian import is_eulerian, find_eulerian_circuit
from utils.vertex_cover import minimum_vertex_cover


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DATA_DIR = ROOT / "data"
GRAPH_FILE = DATA_DIR / "graph.txt"
POSITIONS_FILE = DATA_DIR / "positions.txt"
TRAVERSALS_FILE = DATA_DIR / "traversals.txt"


def _safe_load_graph(path: Path) -> Graph:
    try:
        return Graph.create_from_file(str(path))
    except FileNotFoundError:
        print(f"[Error] Graph file not found: {path}")
        raise
    except Exception as e:
        print(f"[Error] Cannot read graph from {path}: {e}")
        raise

def _safe_load_positions(path: Path):
    try:
        return read_positions(str(path))
    except FileNotFoundError:
        print(f"[Error] Positions file not found: {path}")
        return {}
    except Exception as e:
        print(f"[Error] Cannot read positions from {path}: {e}")
        return {}


def console():
    try:
        g = _safe_load_graph(GRAPH_FILE)
    except Exception:
        print("Cannot start without a valid graph file. Exiting.")
        return
    positions = _safe_load_positions(POSITIONS_FILE)

    print("\n==== GRAPH APPLICATION ====")

    while True:
        print(
            "\nMain menu\n"
            " 1. Print graph (specific format)\n"
            " 2. Switch graph type (directed/undirected)\n"
            " 3. Switch graph weight mode (weighted/unweighted)\n"
            " 4. Add vertex\n"
            " 5. Add edge\n"
            " 6. Remove vertex\n"
            " 7. Remove edge\n"
            " 8. Number of vertices\n"
            " 9. Number of edges\n"
            "10. Check if edge exists\n"
            "11. Neighbors of a vertex\n"
            "12. Inbound neighbors of a vertex\n"
            "13. List all vertices\n"
            "14. BFS (iterator)\n"
            "15. DFS (iterator)\n"
            "16. Uniform Cost Search (UCS)\n"
            "17. Greedy Best-First Search (GBFS)\n"
            "18. Compare UCS vs GBFS\n"
            "19. Prim MST + height\n"
            "20. Reconstruct binary tree (from traversals.txt)\n"
            "21. Eulerian check + circuit\n"
            "22. Approximate Minimum Vertex Cover\n"
            "23. Display adjacency list\n"
            "24. Exit (or 'q')\n"
        )

        action = input("Choose option: ").strip()

        if action in {"24", "q", "quit", "exit"}:
            print("Exiting the application. Goodbye!")
            break

        elif action == '1':
            print(str(g))

        elif action == '2':
            desired = input("Type (directed/undirected): ").strip().lower()
            directed = (desired == "directed")
            g.change_if_directed(directed)
            print("Graph was updated!")

        elif action == '3':
            desired = input("Enter the type of the graph (weighted/unweighted): ").strip().lower()
            weighted = (desired == "weighted")
            g.change_if_weighted(weighted)
            note = "Weights were (re)initialized to 0 on existing edges." if weighted else "Weights removed."
            print(f"The graph was updated! {note}")

        elif action == '4':
            try:
                vertex = input("New vertex: ").strip()
                g.add_vertex(vertex)
                print(f"Vertex {vertex} was added to the graph.")
            except ValueError as e:
                print("Error:", e)

        elif action == '5':
            try:
                initial_vertex = input("Initial vertex: ").strip()
                terminal_vertex = input("Terminal vertex: ").strip()
                if g.weighted:
                    try:
                        weight = int(input("Edge weight (int): ").strip())
                    except ValueError:
                        print("Invalid weight. Edge not added.")
                        continue
                    g.add_edge(initial_vertex, terminal_vertex, weight)
                else:
                    g.add_edge(initial_vertex, terminal_vertex)
                print(f"Edge {initial_vertex} -> {terminal_vertex}  was added to the graph.")
            except ValueError as e:
                print("Error:", e)

        elif action == '6':
            try:
                vertex = input("Vertex to remove: ").strip()
                g.remove_vertex(vertex)
                print(f"Vertex {vertex} was removed from the graph.")
            except ValueError as e:
                print("Error:", e)

        elif action == '7':
            try:
                initial_vertex = input("Initial vertex: ").strip()
                terminal_vertex = input("Terminal vertex: ").strip()
                g.remove_edge(initial_vertex,terminal_vertex)
                print(f"Edge {initial_vertex} -> {terminal_vertex} was removed from the graph.")
            except ValueError as e:
                print("Error:", e)

        elif action == '8':
            print("Vertices:", g.get_v())

        elif action == '9':
            print("Edges:", g.get_e())

        elif action == '10':
            try:
                initial_vertex = input("Initial vertex: ").strip()
                terminal_vertex = input("Terminal vertex: ").strip()
                print("Exists" if g.is_edge(initial_vertex, terminal_vertex) else "Does not exist")
            except ValueError as e:
                print("Error:", e)

        elif action == '11':
            try:
                vertex = input("Vertex: ").strip()
                print("Neighbors:", sorted(list(g.neighbors(vertex)), key=str))
            except ValueError as e:
                print("Error:", e)

        elif action == '12':
            try:
                vertex = input("Vertex: ").strip()
                print("Inbound neighbors:", sorted(list(g.inbound_neighbors(vertex)), key=str))
            except ValueError as e:
                print("Error:", e)

        elif action == '13':
            vertices = sorted(g.get_vertices(),key=str)
            print("Vertices:", vertices)

        elif action == '14':
            start_vertex = input("Start vertex: ").strip()
            try:
                for node, dist in g.bfs_iterator(start_vertex):
                    print(f"Visited {node} at distance {dist}")
            except ValueError as e:
                print("Error:", e)

        elif action == '15':
            start_vertex = input("Start vertex: ").strip()
            try:
                for node, depth in g.dfs_iterator(start_vertex):
                    print(f"Visited {node} at depth {depth}")
            except ValueError as e:
                print("Error:", e)

        elif action == '16':
            start = input("Start vertex: ").strip()
            end = input("End vertex: ").strip()
            try:
                cost, path, time, _ = uniform_cost_search(g, start, end)
                print("\nUniform Cost Search:")
                print(f"  Cost: {cost}")
                print(f"  Path: {path}")
                print(f"  Time: {time} ms")
            except Exception as e:
                print("Error:", e)

        elif action == '17':
            start = input("Start vertex: ").strip()
            end = input("End vertex: ").strip()
            if start not in positions or end not in positions:
                print(f"Positions missing for '{start}' or '{end}'. File: {POSITIONS_FILE}")
                continue
            try:
                _, path, time, _ = greedy_best_first_search(g, start, end, positions)
                print("\nGBFS:")
                print(f"  Path: {path}")
                print(f"  Time: {time} ms")
            except Exception as e:
                print("Error:", e)

        elif action == '18':
            start = input("Start vertex: ").strip()
            end = input("End vertex: ").strip()
            if start not in positions or end not in positions:
                print(f"Positions missing for '{start}' or '{end}'. File: {POSITIONS_FILE}")
                continue
            ucs_cost, ucs_path, ucs_time, ucs_steps = uniform_cost_search(g, start, end)
            _, gbfs_path, gbfs_time, gbfs_steps = greedy_best_first_search(g, start, end, positions)
            print(f"\nMinimum cost walk {start} to {end}:")
            print(f"  UCS : time {ucs_time} ms, cost {ucs_cost}, path {', '.join(ucs_path)}")
            print(f"  GBFS: time {gbfs_time} ms, path {', '.join(gbfs_path)}")
            print("\nComparison:")
            print(f"{'':12} {'g.cost':>8} {'pq.push':>9} {'pq.pop':>8}")
            print(f"{'UCS':12} {ucs_steps.get('g.cost', '-'):>8} {ucs_steps.get('pq.push', '-'):>9} {ucs_steps.get('pq.pop', '-'):>8}")
            print(f"{'GBFS':12} {'-':>8} {gbfs_steps.get('pq.push', '-'):>9} {gbfs_steps.get('pq.pop', '-'):>8}")

        elif action == '19':
            if g.directed:
                print("Error: Prim's algorithm requires an undirected graph.")
                continue
            start_vertex = input("Start vertex for Prim's algorithm: ").strip()
            try:
                mst = prim_mst(g, start_vertex)
                root = input("Root vertex to compute MST height: ").strip()
                height = compute_height(mst, root)
                print(f"Height of MST from '{root}': {height}")
                print("\nMST adjacency:")
                mst.display()
            except Exception as e:
                print("Error:", e)

        elif action == '20':
            try:
                inorder, preorder, postorder = read_traversals(str(TRAVERSALS_FILE))
                print("Inorder:", inorder)
                print("Preorder:", preorder)
                print("Postorder:", postorder)
                tree = {}
                build_tree(tree, preorder, inorder)
                print("\nReconstructed Tree (node -> [left_child, right_child]):")
                for node, children in tree.items():
                    print(f"{node} -> {children}")
            except Exception as e:
                print("Error:", e)

        elif action == '21':
            if g.directed:
                print("Graph must be undirected.")
                continue
            try:
                if is_eulerian(g):
                    print("Graph is Eulerian.")
                    circuit = find_eulerian_circuit(g)
                    print("Eulerian Circuit:")
                    print(" -> ".join(str(v) for v in circuit))
                else:
                    print("Graph is not Eulerian.")
            except Exception as e:
                print("Error:", e)

        elif action == '22':
            if g.directed:
                print("Graph must be undirected.")
                continue
            try:
                cover = minimum_vertex_cover(g)
                print("Approximate Minimum Vertex Cover:")
                print(", ".join(str(v) for v in sorted(cover, key=str)))
            except Exception as e:
                print("Error:", e)

        elif action == '23':
            g.display()

        else:
            print("Invalid option, please choose a number between 1 and 24 (or 'q').")


