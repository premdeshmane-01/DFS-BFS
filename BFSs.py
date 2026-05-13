from collections import deque

def bfs(graph, start, n):
    visited = [False] * n
    queue = deque([start])
    visited[start] = True
    while queue:
        u = queue.popleft()
        print(u, end=" ")
        for v in graph[u]:
            if not visited[v]:
                visited[v] = True
                queue.append(v)

def dfs(graph, start, n):
    visited = [False] * n
    stack = [start]
    visited[start] = True
    while stack:
        u = stack.pop()
        print(u, end=" ")
        for v in graph[u]:
            if not visited[v]:
                visited[v] = True
                stack.append(v)

n = int(input("Vertices: "))
e = int(input("Edges: "))
graph = [[] for _ in range(n)]

print("Enter edges (u v):")
for _ in range(e):
    u, v = map(int, input().split())
    graph[u].append(v)

print("BFS:", end=" "); bfs(graph, 0, n)
print("\nDFS:", end=" "); dfs(graph, 0, n)