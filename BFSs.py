from collections import deque


def bfs(graph,start,n):
    visited = [False] * n
    queue  = deque([start])
    visited[start] = True
    while queue:
        u = queue.popleft()
        print(u , end = " ")
        for v in graph[u]:
            if not visited[v]:
                visited[v] = True
                queue.append(v)

n = int(input("enter the number of vertices :  "))
e  = int(input(" Enter hte number of edges : "))


graph = [[] for _ in range(n)]

print(" Enet the edes ( u,v : )")
for _ in range (e):
    u, v = map(int, input().split())
    graph[u].append(v)
