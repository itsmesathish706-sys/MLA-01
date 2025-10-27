# Depth First Search (DFS) in Python

def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()  # To track visited nodes
    visited.add(start)
    print(start, end=" ")  # Visit the current node

    # Explore all unvisited neighbors
    for neighbour in graph[start]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited)

# Example graph (adjacency list representation)
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

# Starting node
print("Depth First Search Traversal:")
dfs(graph, 'A')
