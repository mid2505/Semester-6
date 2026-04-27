
from collections import deque

class Graph:
    def __init__(self):
        self.adj_list = {}

    def add_node(self, node):
        if node in self.adj_list:
            print(f"Node '{node}' already exists.")
        else:
            self.adj_list[node] = []
            print(f"Node '{node}' added.")

    def add_edge(self, node1, node2):
        if node1 not in self.adj_list or node2 not in self.adj_list:
            print("Error: One or both nodes do not exist.")
            return
        if node2 in self.adj_list[node1]:
            print("Edge already exists.")
            return
        self.adj_list[node1].append(node2)
        self.adj_list[node2].append(node1)
        print(f"Edge added between {node1} and {node2}.")

    def delete_edge(self, node1, node2):
        if node1 not in self.adj_list or node2 not in self.adj_list:
            print("Error: Invalid node names.")
            return
        if node2 not in self.adj_list[node1]:
            print("Error: No such edge exists.")
            return
        self.adj_list[node1].remove(node2)
        self.adj_list[node2].remove(node1)
        print(f"Edge between {node1} and {node2} deleted.")

    def delete_node(self, node):
        if node not in self.adj_list:
            print("Invalid node name.")
            return
        neighbors = self.adj_list[node]
        for i in range(len(neighbors)):
            for j in range(i + 1, len(neighbors)):
                n1, n2 = neighbors[i], neighbors[j]
                if n2 not in self.adj_list[n1]:
                    self.adj_list[n1].append(n2)
                    self.adj_list[n2].append(n1)
        for neighbor in neighbors:
            self.adj_list[neighbor].remove(node)
        del self.adj_list[node]
        print(f"Node '{node}' deleted and neighbors re-linked.")

    def get_adjacency_list(self):
        if not self.adj_list:
            print("Graph is empty.")
            return
        for node, neighbors in self.adj_list.items():
            print(f"  {node} -> {neighbors}")

    def bfs_search(self, start, goals):
        if start not in self.adj_list:
            print("Start node not in graph.")
            return None
        
        goals_set = set(goals)
        visited = {start}
        parent = {start: None}
        queue = deque([start])
        
        step = 1
        print(f"\n--- BFS Step-by-Step Trace ---")
        
        while queue:
            print(f"\nStep {step}:")
            print(f"  Current Queue: {list(queue)}")
            
            current = queue.popleft()
            print(f"  Processing Node: {current}")
            
            # Check if current node is a goal
            if current in goals_set:
                print(f"  GOAL '{current}' FOUND!")
                return self._reconstruct_path(parent, current)
            
            # Explore neighbors
            neighbors = self.adj_list[current]
            print(f"  Neighbors of {current}: {neighbors}")
            
            for neighbor in neighbors:
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent[neighbor] = current
                    queue.append(neighbor)
                    print(f"    -> Adding {neighbor} to Queue (Path so far: {self._reconstruct_path(parent, neighbor)})")
                else:
                    print(f"    -> Skipping {neighbor} (Already visited)")
            
            step += 1

        print("\nQueue is empty. No path found.")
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
        print("\n1. Add Node | 2. Add Edge | 3. Delete Node | 4. Delete Edge | 5. Display Graph | 6. BFS Search | 7. Exit")
        choice = input("Choice: ").strip()

        if choice == '1':
            graph.add_node(input("Node: ").strip().upper())
        elif choice == '2':
            graph.add_edge(input("N1: ").strip().upper(), input("N2: ").strip().upper())
        elif choice == '3':
            graph.delete_node(input("Node: ").strip().upper())
        elif choice == '4':
            graph.delete_edge(input("N1: ").strip().upper(), input("N2: ").strip().upper())
        elif choice == '5':
            graph.get_adjacency_list()
        elif choice == '6':
            s = input("Start Node: ").strip().upper()
            g = input("Goal Node(s) (comma separated): ").strip().upper().split(",")
            path = graph.bfs_search(s, [x.strip() for x in g])
            if path:
                print(f"\nFINAL SHORTEST PATH: {' -> '.join(path)}")
        elif choice == '7':
            print("Exiting...")
            break

if __name__ == "__main__":
    main()

