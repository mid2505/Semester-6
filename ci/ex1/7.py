import heapq
from collections import deque

class Graph:
    def __init__(self):
        # adj_list will now store (neighbor, weight) tuples
        self.adj_list = {}

    def add_node(self, node):
        if node in self.adj_list:
            print(f"Node '{node}' already exists.")
        else:
            self.adj_list[node] = []
            print(f"Node '{node}' added.")

    def add_edge(self, node1, node2, weight=1):
        if node1 not in self.adj_list or node2 not in self.adj_list:
            print("Error: One or both nodes do not exist.")
            return
        # Check if edge exists (ignoring weight for simplicity)
        if any(neighbor == node2 for neighbor, w in self.adj_list[node1]):
            print("Edge already exists.")
            return
        self.adj_list[node1].append((node2, weight))
        self.adj_list[node2].append((node1, weight))
        print(f"Edge added between {node1} and {node2} with weight {weight}.")

    def delete_edge(self, node1, node2):
        if node1 not in self.adj_list or node2 not in self.adj_list:
            print("Error: Invalid node names.")
            return
        self.adj_list[node1] = [n for n in self.adj_list[node1] if n[0] != node2]
        self.adj_list[node2] = [n for n in self.adj_list[node2] if n[0] != node1]
        print(f"Edge between {node1} and {node2} deleted.")

    def delete_node(self, node):
        if node in self.adj_list:
            del self.adj_list[node]
            for i in self.adj_list:
                self.adj_list[i] = [n for n in self.adj_list[i] if n[0] != node]
            print(f"Node '{node}' deleted.")
        else:
            print("Node not found.")

    def get_adjacency_list(self):
        if not self.adj_list:
            print("Graph is empty.")
            return
        for node, neighbors in self.adj_list.items():
            print(f"  {node} -> {neighbors}")

    # --- Uniform Cost Search (UCS) ---
    def ucs_search(self, start, goals):
        if start not in self.adj_list:
            print("Start node not in graph.")
            return None

        goals_set = set(goals)
        # Priority Queue stores: (cumulative_cost, current_node, path_taken)
        pq = [(0, start, [start])]
        visited = {} # Stores node: min_cost_to_reach

        print(f"\n--- UCS Step-by-Step Trace ---")
        while pq:
            cost, current, path = heapq.heappop(pq)

            if current in goals_set:
                print(f"  GOAL '{current}' FOUND with Total Cost: {cost}")
                return path, cost

            if current in visited and visited[current] <= cost:
                continue
            
            visited[current] = cost
            print(f"Expanding {current} (Total Cost: {cost})")

            for neighbor, weight in self.adj_list[current]:
                new_cost = cost + weight
                if neighbor not in visited or new_cost < visited[neighbor]:
                    heapq.heappush(pq, (new_cost, neighbor, path + [neighbor]))
        
        return None, None

    def bfs_search(self, start, goals):
        if start not in self.adj_list: return None
        goals_set = set(goals)
        visited = {start}; parent = {start: None}; queue = deque([start])
        while queue:
            current = queue.popleft()
            if current in goals_set: return self._reconstruct_path(parent, current)
            for neighbor, weight in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor); parent[neighbor] = current; queue.append(neighbor)
        return None

    def dfs_search(self, start, goals):
        if start not in self.adj_list: return None
        goals_set = set(goals); visited = set(); stack = [start]; parent = {start: None}
        while stack:
            current = stack.pop()
            if current in visited: continue
            visited.add(current)
            if current in goals_set: return self._reconstruct_path(parent, current)
            for neighbor, weight in reversed(self.adj_list[current]):
                if neighbor not in visited:
                    parent[neighbor] = current; stack.append(neighbor)
        return None

    def _reconstruct_path(self, parent, end_node):
        path = []
        curr = end_node
        while curr is not None:
            path.append(curr)
            curr = parent[curr]
        path.reverse()
        return path

def main():
    graph = Graph()
    while True:
        print("\n1. Add Node | 2. Add Edge (Weighted) | 3. Delete Node | 4. Delete Edge")
        print("5. Display Graph | 6. BFS | 7. DFS | 8. Uniform Cost Search (UCS) | 9. Exit")
        choice = input("Choice: ").strip()

        if choice == '1':
            graph.add_node(input("Node: ").strip().upper())
        elif choice == '2':
            n1 = input("N1: ").strip().upper()
            n2 = input("N2: ").strip().upper()
            w = int(input("Weight: ") or 1)
            graph.add_edge(n1, n2, w)
        elif choice == '3':
            graph.delete_node(input("Node: ").strip().upper())
        elif choice == '4':
            graph.delete_edge(input("N1: ").strip().upper(), input("N2: ").strip().upper())
        elif choice == '5':
            graph.get_adjacency_list()
        elif choice == '6':
            s = input("Start: ").strip().upper()
            g = input("Goal(s): ").strip().upper().split(",")
            path = graph.bfs_search(s, [x.strip() for x in g])
            if path: print(f"BFS PATH: {' -> '.join(path)}")
        elif choice == '7':
            s = input("Start: ").strip().upper()
            g = input("Goal(s): ").strip().upper().split(",")
            path = graph.dfs_search(s, [x.strip() for x in g])
            if path: print(f"DFS PATH: {' -> '.join(path)}")
        elif choice == '8':
            s = input("Start: ").strip().upper()
            g = input("Goal(s): ").strip().upper().split(",")
            path, cost = graph.ucs_search(s, [x.strip() for x in g])
            if path: print(f"UCS PATH: {' -> '.join(path)} (Total Cost: {cost})")
        elif choice == '9':
            break

if __name__ == "__main__":
    main()

