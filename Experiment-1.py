
from collections import deque
from heapq import heappush, heappop

graph = {
    'S': {'A': 1, 'B': 2},
    'A': {'C': 2, 'D': 4},
    'B': {'D': 1},
    'C': {'G': 3},
    'D': {'G': 2},
    'G': {}
}

h = {'S': 5, 'A': 4, 'B': 3,
     'C': 3, 'D': 2, 'G': 0}

start, goal = 'S', 'G'

def path(parent):
    p, n = [], goal
    while n is not None:
        p.append(n)
        n = parent[n]
    return p[::-1]

def cost(p):
    return sum(graph[a][b] for a,b in zip(p,p[1:]))

# DFS
def dfs():
    stack = [start]
    parent = {start: None}
    visited = set()

    while stack:
        n = stack.pop()
        if n in visited: continue
        visited.add(n)
        if n == goal: break
        for v in graph[n]:
            if v not in visited:
                parent[v] = n
                stack.append(v)
    return path(parent), visited

# BFS
def bfs():
    q = deque([start])
    parent = {start: None}
    visited = {start}

    while q:
        n = q.popleft()
        if n == goal: break
        for v in graph[n]:
            if v not in visited:
                visited.add(v)
                parent[v] = n
                q.append(v)
    return path(parent), visited

# A* Search
def astar():
    q = [(h[start], 0, start)]
    parent, g = {start: None}, {start: 0}
    visited = set()

    while q:
        f, c, n = heappop(q)
        if n in visited: continue
        visited.add(n)
        if n == goal: break

        for v, w in graph[n].items():
            new = c + w
            if new < g.get(v, float('inf')):
                g[v], parent[v] = new, n
                heappush(q, (new+h[v], new, v))
    return path(parent), visited

# Display results
for name, fn in [('DFS',dfs),('BFS',bfs),('A*',astar)]:
    p, v = fn()
    print(name, "Path:", p)
    print("Cost:", cost(p))
    print("Nodes explored:", len(v))

print("A* Cost Verified:", cost(['S','B','D','G']))
