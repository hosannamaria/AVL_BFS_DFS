from collections import deque


def add_edge(graph, u, v):
    """Add an undirected edge between u and v."""
    graph.setdefault(u, []).append(v)
    graph.setdefault(v, []).append(u)


def bfs(graph, start):
    """Breadth-First Search: visit level by level using a queue."""
    visited = {start}
    queue = deque([start])
    order = []

    while queue:
        vertex = queue.popleft()          # remove from the FRONT
        order.append(vertex)
        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visited.add(neighbour)    # mark when enqueued
                queue.append(neighbour)
    return order


def dfs_recursive(graph, vertex, visited=None, order=None):
    """Depth-First Search using recursion."""
    if visited is None:
        visited, order = set(), []

    visited.add(vertex)
    order.append(vertex)
    for neighbour in graph[vertex]:
        if neighbour not in visited:
            dfs_recursive(graph, neighbour, visited, order)
    return order


def dfs_iterative(graph, start):
    """Depth-First Search using an explicit stack."""
    visited = set()
    stack = [start]
    order = []

    while stack:
        vertex = stack.pop()              # remove from the TOP
        if vertex not in visited:
            visited.add(vertex)
            order.append(vertex)
            # reversed, so the first neighbour is popped first
            for neighbour in reversed(graph[vertex]):
                if neighbour not in visited:
                    stack.append(neighbour)
    return order


def main():
    graph = {}
    edges = [("A", "B"), ("A", "C"), ("B", "D"),
             ("B", "E"), ("C", "F"), ("E", "F")]
    for u, v in edges:
        add_edge(graph, u, v)

    print("Adjacency list:")
    for vertex in graph:
        print(f"  {vertex}: {graph[vertex]}")

    start = input("Enter start vertex (A-F): ").strip().upper() or "A"
    if start not in graph:
        print("Vertex not found.")
        return

    print("BFS:            ", " -> ".join(bfs(graph, start)))
    print("DFS (recursive):", " -> ".join(dfs_recursive(graph, start)))
    print("DFS (stack):    ", " -> ".join(dfs_iterative(graph, start)))


if __name__ == "__main__":
    main()
