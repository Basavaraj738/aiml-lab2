import heapq
graph = {
    "Gate": [("BlockA", 4), ("BlockB", 2)],
    "BlockA": [("Library", 5)],
    "BlockB": [("BlockA", 1), ("Library", 8)],
    "Library": []
}
h = {"Gate": 7, "BlockA": 4, "BlockB": 5, "Library": 0}
def search(astar):
    q = [(h["Gate"], 0, ["Gate"])]
    while q:
        _, g, path = heapq.heappop(q)
        node = path[-1]
        if node == "Library":
             return path, g
        for n, cost in graph[node]:
             if n not in path:
                 new_g = g + cost
                 f = h[n] + (new_g if astar else 0)
                 heapq.heappush(q, (f, new_g, path + [n]))

print("A* (Path, Cost):", search(True))
print("Best-First (Path, Cost):", search(False))
