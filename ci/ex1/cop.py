from collections import deque

class Graph:
    def __init__(self):
        self.adj_list = {}

    def add_node(self, node):
        if node in self.adj_list:
            print("Building already exists")
        else:
            self.adj_list[node] = []
            print("Building added")

    def add_edge(self, node1, node2):
        if node1 not in self.adj_list or node2 not in self.adj_list:
            print("Give proper existing building names")
            return
        if node2 in self.adj_list[node1]:
            print("Path already Exist")
            return
        self.adj_list[node1].append(node2)
        self.adj_list[node2].append(node1)
        print("New walkway added")

    def delete_edge(self, node1, node2):
        if node1 not in self.adj_list or node2 not in self.adj_list:
            print("Invalid building names")
            return
        if node2 not in self.adj_list[node1]:
            print("NO such walkway exist")
            return
        self.adj_list[node1].remove(node2)
        self.adj_list[node2].remove(node1)
        print("Walkway deleted")

    def delete_node(self, node):
        if node not in self.adj_list:
            print("Invalid building names")
            return
        for i in self.adj_list[node]:
            self.adj_list[i].remove(node)
        del self.adj_list[node]
        print("Building and it's pathways are rmeoved")

    def get_adjacency_list(self):
        if not self.adj_list:
            print("No buildings in the graph.")
            return
        print("Current adjacency list (Buildings and walkways):")
        for i, j in self.adj_list.items():
            print(f"  {i} - {j}")

    # BFS search from start to ANY of the goal nodes.
    # Returns shortest path (in edges) as a list, or None if not found.
    def bfs_search(self, start, goals):
        if start not in self.adj_list:
            print("Invalid starting building name")
            return None

        # goals can be a list/tuple/set; convert to set for O(1) lookup
        goals_set = set(goals)

        # (Optional) ignore goal names not in graph, but still allow search
        missing_goals = [g for g in goals_set if g not in self.adj_list]
        if missing_goals:
            print("Warning: these goal buildings are not in the graph:", missing_goals)

        # If start itself is a goal
        if start in goals_set:
            return [start]

        visited = set([start])
        parent = {start: None}  # to reconstruct path
        q = deque([start])

        while q:
            node = q.popleft()

            for neighbor in self.adj_list[node]:
                if neighbor in visited:
                    continue

                visited.add(neighbor)
                parent[neighbor] = node

                # Goal test when discovered (standard BFS shortest-path)
                if neighbor in goals_set:
                    return self._reconstruct_path(parent, neighbor)

                q.append(neighbor)

        return None

    def _reconstruct_path(self, parent, end):
        path = []
        cur = end
        while cur is not None:
            path.append(cur)
            cur = parent[cur]
        path.reverse()
        return path


def main():
    graph = Graph()

    while True:
        print(
            "\n---EX-1 : BFS Algorithm---\n\n"
            "1. Add a building\n"
            "2. Add a walkway\n"
            "3. Delete a building\n"
            "4. Delete a walkway\n"
            "5. Display adjacency list\n"
            "6. BFS Search (start -> goal(s))\n"
            "7. Exit\n"
        )
        choice = input("Enter choice : ").strip()

        if choice == '1':
            building = input("Enter building name: ").strip()
            graph.add_node(building)

        elif choice == '2':
            b1 = input("Enter building1 name: ").strip()
            b2 = input("Enter building2 name: ").strip()
            graph.add_edge(b1, b2)

        elif choice == '3':
            building = input("Enter building name: ").strip()
            graph.delete_node(building)

        elif choice == '4':
            b1 = input("Enter building1 name: ").strip()
            b2 = input("Enter building2 name: ").strip()
            graph.delete_edge(b1, b2)

        elif choice == '5':
            graph.get_adjacency_list()

        elif choice == '6':
            start = input("Enter starting building name: ").strip()
            goals_raw = input("Enter goal building name(s) (comma separated): ").strip()

            # allow multiple goals separated by commas
            goals = [g.strip() for g in goals_raw.split(",") if g.strip()]

            if not goals:
                print("Please enter at least one goal.")
                continue

            path = graph.bfs_search(start, goals)
            if path is None:
                print(f"No path found from '{start}' to any of {goals}")
            else:
                # the found goal is the last node in the path
                print("Found goal:", path[-1])
                print("Shortest path:", " -> ".join(path))
                print("Distance (edges):", len(path) - 1)

        elif choice == '7':
            print("EXITED...")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
