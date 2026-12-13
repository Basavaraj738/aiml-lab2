from collections import deque

campus = {
    "Classroom": ["Admin", "Lab"],
    "Admin": ["Classroom", "Canteen", "Library"],
    "Lab": ["Classroom", "Hostel"],
    "Canteen": ["Admin", "Library"],
    "Hostel": ["Lab", "Library"],
    "Library": ["Admin", "Canteen", "Hostel"]
}
q = deque([["Classroom"]])
seen, visited = {"Classroom"}, []
while q:
    path = q.popleft()
    node = path[-1]
    visited.append(node)
    if node == "Library":
        break
    for n in campus[node]:
        if n not in seen:
            seen.add(n)
            q.append(path + [n])
print("Visited Order:", visited)
print("Shortest Path:", path, "| Steps:", len(path)-1)
