import heapq
city = {
    "Home": ["Clinic_A", "Junction_B"],
    "Clinic_A": ["City_Hospital"],
    "Junction_B": ["Metro_Hospital", "City_Hospital"],
    "Metro_Hospital": ["City_Hospital"],
    "City_Hospital": []
}
h = {
    "Home": 10,
    "Clinic_A": 6,
    "Junction_B": 4,
    "Metro_Hospital": 2,
    "City_Hospital": 0
}
q, seen = [(h["Home"], ["Home"])], set()
while q:
    _, path = heapq.heappop(q)
    node = path[-1]
    if node == "City_Hospital":
        print("Selected Path:", path)
        break
    if node not in seen:
        seen.add(node)
        for n in city[node]:
             heapq.heappush(q, (h[n], path + [n]))
