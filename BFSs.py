from collections import deque

# Add Edge
def add_edge(graph, u, v):
    graph[u].append(v)


# BFS
def bfs(start, graph, visited):

    queue = deque([start])

    visited[start] = True

    while queue:

        node = queue.popleft()

        print(node, end=" ")

        for neighbor in graph[node]:

            if not visited[neighbor]:

                queue.append(neighbor)

                visited[neighbor] = True


# DFS
def dfs(start, graph, visited):

    stack = [start]

    visited[start] = True

    while stack:

        node = stack.pop()

        print(node, end=" ")

        for neighbor in graph[node]:

            if not visited[neighbor]:

                stack.append(neighbor)

                visited[neighbor] = True


# Main
vertices = int(input("Enter number of vertices: "))
edges = int(input("Enter number of edges: "))

graph = [[] for _ in range(vertices)]

visited = [False] * vertices

print("Enter edges:")

for _ in range(edges):

    u, v = map(int, input().split())

    add_edge(graph, u, v)


print("\nBFS:")
bfs(0, graph, visited)

visited = [False] * vertices

print("\nDFS:")
dfs(0, graph, visited)