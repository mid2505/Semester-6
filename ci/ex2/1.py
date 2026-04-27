import heapq
class Graph:
        def __init__(self):
                self.graph = {}
                self.heuristic = {}
    # 2. Add node
        def add_node(self, node):
                if node not in self.graph:
                        self.graph[node] = []
                        #print(f"Node '{node}' added.")
                else:
                        print("Node already exists.")
    # 3. Add weighted edge
        def add_edge(self, u, v, cost):
                if u not in self.graph or v not in self.graph:
                        print("Both nodes must exist.")
                        return
                self.graph[u].append((v, cost))
                self.graph[v].append((u, cost))  # undirected
                #print(f"Edge {u} <-> {v} with cost {cost} added.")
    # 4. Add heuristic cost
        def add_heuristic(self, node, h):
                self.heuristic[node] = h
                #print(f"Heuristic for '{node}' set to {h}")
    # 5. Display graph
        def display_graph(self):
                print("\nGraph (Adjacency List):")
                for node in self.graph:
                        print(f"{node} -> {self.graph[node]}")
    # 6. Display node adjacency list
        def display_node_adj(self, node):
                if node in self.graph:
                        print(f"{node} -> {self.graph[node]}")
                else:
                        print("Node not found.")
    # 7. Delete node
        def delete_node(self, node):
                if node not in self.graph:
                        print("Node not found.")
                        return
                del self.graph[node]
                for n in self.graph:
                        self.graph[n] = [(v, c) for v, c in self.graph[n] if v != node]
                self.heuristic.pop(node, None)
                print(f"Node '{node}' deleted.")
   # 8. Delete edge
        def delete_edge(self, u, v):
                if u in self.graph:
                        self.graph[u] = [(x, c) for x, c in self.graph[u] if x != v]
                if v in self.graph:
                        self.graph[v] = [(x, c) for x, c in self.graph[v] if x != u]
                print(f"Edge {u} <-> {v} deleted.")
    # 9. Perform A* Search
        def a_star(self, start, goal):
                fringe = []
                heapq.heappush(fringe, (self.heuristic.get(start, 0), 0, start, [start]))
                visited = {}
                print("\nA* Search (Fringe at each step):")
                while fringe:
                        f, g, node, path = heapq.heappop(fringe)
                        print(f"Expand: {node}, g={g}, f={f}")
                        print("Fringe:", [(x[2], x[0]) for x in fringe])
                        if node == goal:
                                return path, g
                        if node in visited and visited[node] <= g:
                                continue
                        visited[node] = g
                        #print("Fringe:", [(x[2], x[0]) for x in fringe])
                        #print(f"Expanding: {node} (g={g}, f={f})")
                        for neighbor, cost in self.graph.get(node, []):
                                #if neighbor not in visited:
                                new_g = g + cost
                                new_f = new_g + self.heuristic.get(neighbor, 0)
                                heapq.heappush(fringe, (new_f, new_g, neighbor, path + [neighbor]))
                return None, None
    # 10. Print all possible paths (DFS based)
        def all_paths(self, start, goal):
                def dfs(current, goal, path, cost, visited):
                        if current == goal:
                                h_goal = self.heuristic.get(goal,0)
                                total_f = cost + h_goal
                                paths.append((path[:], total_f))
                                return
                        for neighbor, weight in self.graph.get(current, []):
                                if neighbor not in visited:
                                        visited.add(neighbor)
                                        dfs(neighbor, goal, path + [neighbor], cost + weight, visited)
                                        visited.remove(neighbor)
                paths = []
                dfs(start, goal, [start], 0, {start})
                for p,f in paths:
                   print(f"Path: {' -> '.join(p)} | Total cost f(n): {f}")

g = Graph()
n=int(input("Enter number of nodes:"))
print("Enter Nodes:")
for i in range(n):
        g.add_node(input())
e=int(input("Enter number of Edges:"))
print("Enter Edges(u v w): ")
for i in range(e):
        u,v,w=input().split()
        g.add_edge(u,v,int(w))
#start=input("Enter Start Node: ")
goal=input("Enter Goal Node: ")
print("Enter Heuristic cost to goal(",goal,"):")
for i in range(n):
        g.add_heuristic(goal,int(input()))
while True:
        print("\n--- A* SEARCH MENU ---")
        print("1. Add Node")
        print("2. Add Weighted Edge")
        print("3. Add Heuristic Cost")
        print("4. Display Graph")
        print("5. Display Node Adjacency List")
        print("6. Delete Node")
        print("7. Delete Edge")
        print("8. A* Search")
        print("9. Print All Possible Paths")
        print("10. Exit")
        choice = int(input("Enter choice: "))
        if choice == 1:
                g.add_node(input("Enter node name: "))
        elif choice == 2:
                u = input("Enter node u: ")
                v = input("Enter node v: ")
                w = int(input("Enter cost: "))
                g.add_edge(u, v, w)
        elif choice == 3:
                node = input("Enter node: ")
                h = int(input("Enter heuristic value: "))
                g.add_heuristic(node, h)
        elif choice == 4:
                g.display_graph()
        elif choice == 5:
                g.display_node_adj(input("Enter node: "))
        elif choice == 6:
                g.delete_node(input("Enter node: "))
        elif choice == 7:
                u = input("Enter node u: ")
                v = input("Enter node v: ")
                g.delete_edge(u, v)
        elif choice == 8:
                start = input("Enter start node: ")
                #goal = input("Enter goal node: ")
                path, cost = g.a_star(start, goal)
                if path:
                        print("\nOptimal Path:", " -> ".join(path))
                        print("Total Cost:", cost)
                else:
                        print("Goal not reachable.")
        elif choice == 9:
                start = input("Enter start node: ")
                goal = input("Enter goal node: ")
                print("\nAll Possible Paths:")
                paths = g.all_paths(start, goal)
                #for p in paths:
                #       print(" -> ".join(p))
        elif choice == 10:
                print("Exiting...")
                break
        else:
             print("Invalid choice.")
