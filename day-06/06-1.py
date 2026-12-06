from collections import deque

with open("input/6.dat") as f:
    lines = map(str.strip, f.readlines())

graph = {}
for l in lines:
    a, bs = l.split("-")
    a = int(a)
    bs = set(map(int, bs.split(",")))
    graph[a] = graph.get(a, set())
    for x in bs:
        graph[x] = graph.get(x, set())
        graph[a].add(x)
        graph[x].add(a)

corners = set()
edges = set()
interiors = set()
guinea = set()

for k in graph.keys():
    guinea.add(k)
    match len(graph[k]):
        case 2:
            corners.add(k)
        case 3:
            edges.add(k)
        case _:
            interiors.add(k)

visited = set()
q = deque()
q.extend(corners)
last = None
while q:
    curr = q.popleft()
    if curr in visited:
        continue
    visited.add(curr)
    last = curr

    for x in graph[curr]:
        q.append(x)

print(last)
