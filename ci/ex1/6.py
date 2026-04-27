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

    # Option 4: Simple deletion
    def delete_node(self, node):
        if node in self.adj_list:
            del self.adj_list[node]
            for i in self.adj_list:
                if node in self.adj_list[i]:
                    self.adj_list[i].remove(node)
            print(f"Node '{node}' deleted.")
        else:
            print("Node not found.")

    # Option 3: Deletion with neighbor re-linking
    def delete_node_link(self, node):
        if node not in self.adj_list:
            print("Invalid node name.")
            return
        neighbors = self.adj_list[node]
        # Link all neighbors of the deleted node to each other
        for i in range(len(neighbors)):
            for j in range(i + 1, len(neighbors)):
                n1, n2 = neighbors[i], neighbors[j]
                if n2 not in self.adj_list[n1]:
                    self.adj_list[n1].append(n2)
                    self.adj_list[n2].append(n1)
        
        # Remove the node from neighbors' lists
        for neighbor in neighbors:
            if node in self.adj_list[neighbor]:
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
            print(f"\nStep {step}: Queue: {list(queue)}")
            current = queue.popleft()
            if current in goals_set:
                print(f"  GOAL '{current}' FOUND!")
                return self._reconstruct_path(parent, current)

            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent[neighbor] = current
                    queue.append(neighbor)
            step += 1
        return None

    def dfs_search(self, start, goals):
        if start not in self.adj_list:
            print("Start node not in graph.")
            return None

        goals_set = set(goals)
        visited = set()
        parent = {start: None}
        stack = [start]
        step = 1

        print(f"\n--- DFS Step-by-Step Trace ---")
        while stack:
            print(f"\nStep {step}: Stack: {stack}")
            current = stack.pop()

            if current in visited: continue
            visited.add(current)

            if current in goals_set:
                print(f"  GOAL '{current}' FOUND!")
                return self._reconstruct_path(parent, current)

            for neighbor in reversed(self.adj_list[current]):
                if neighbor not in visited:
                    parent[neighbor] = current
                    stack.append(neighbor)
            step += 1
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
        print("\n1. Add Node | 2. Add Edge | 3. Delete Node (Relink) | 4. Delete Node (Simple)")
        print("5. Delete Edge | 6. Display Graph | 7. BFS Search | 8. DFS Search | 9. Exit")
        choice = input("Choice: ").strip()

        if choice == '1':
            graph.add_node(input("Node: ").strip().upper())
        elif choice == '2':
            graph.add_edge(input("N1: ").strip().upper(), input("N2: ").strip().upper())
        elif choice == '3':
            graph.delete_node_link(input("Node to relink: ").strip().upper())
        elif choice == '4':
            graph.delete_node(input("Node to delete: ").strip().upper())
        elif choice == '5':
            graph.delete_edge(input("N1: ").strip().upper(), input("N2: ").strip().upper())
        elif choice == '6':
            graph.get_adjacency_list()
        elif choice == '7':
            s = input("Start Node: ").strip().upper()
            g = input("Goal Node(s) (split by comma): ").strip().upper().split(",")
            path = graph.bfs_search(s, [x.strip() for x in g])
            if path: print(f"PATH: {' -> '.join(path)}")
        elif choice == '8':
            s = input("Start Node: ").strip().upper()
            g = input("Goal Node(s) (split by comma): ").strip().upper().split(",")
            path = graph.dfs_search(s, [x.strip() for x in g])
            if path: print(f"PATH: {' -> '.join(path)}")
        elif choice == '9':
            break

if __name__ == "__main__":
    ain()

