variables = ["WA", "NT", "SA", "Q", "NSW", "V", "T"]
domains = ["Red", "Green", "Blue"]
neighbors = {
    "WA": ["NT", "SA"],
    "NT": ["WA", "SA", "Q"],
    "SA": ["WA", "NT", "Q", "NSW", "V"],
    "Q": ["NT", "SA", "NSW"],
    "NSW": ["Q", "SA", "V"],
    "V": ["SA", "NSW"],
    "T": []
}
def backtrack(a):
    if len(a) == len(variables):
        return a.copy()
    v = next(v for v in variables if v not in a)
    for c in domains:
        if all(a.get(n) != c for n in neighbors[v]):
            a[v] = c
            result = backtrack(a)
            if result is not None:
                return result
            del a[v]
    return None

print("Map Coloring Solution:", backtrack({}))
