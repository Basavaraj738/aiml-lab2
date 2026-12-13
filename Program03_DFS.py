network = {
    "PC1": ["PC2", "PC3"],
    "PC2": ["PC4", "PC5"],
    "PC3": ["PC6"],
    "PC4": [],
    "PC5": ["PC6"],
    "PC6": []
}
def dfs(node, visited):
    if node not in visited:
        visited.append(node)
        for n in network[node]:
            dfs(n, visited)
    return visited

print("Recursive DFS:", dfs("PC1", []))
stack, visited = ["PC1"], []
while stack:
    node = stack.pop()
    if node not in visited:
        visited.append(node)
        stack.extend(reversed(network[node]))
print("Stack DFS:", visited)
