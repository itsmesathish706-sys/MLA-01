# Breadth First Search (BFS) in Python

from collections import deque

def bfs(graph, start):
    visited = set()         # To keep track of visited nodes
    queue = deque([start])  # Queue for BFS
    visited.add(start)

    print("BFS Traversal:", end=" ")
    while queue:
        vertex = queue.popleft()
        print(vertex, end=" ")

        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

# Example graph represented as a dictionary
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

# Starting node
bfs(graph, 'A')
