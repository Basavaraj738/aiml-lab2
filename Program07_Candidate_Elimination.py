from itertools import product
data = [
    (('High', 'High', 'Yes'), True),
    (('High', 'Medium', 'Yes'), True),
    (('Low', 'High', 'No'), False),
    (('High', 'High', 'No'), True)
]
domains = [
    ('High', 'Low', '?'),
    ('High', 'Medium', 'Low', '?'),
    ('Yes', 'No', '?')
]
V = list(product(*domains)) + [('0', '0', '0')]
def covers(h, x):
    return all(a == '?' or a == b for a, b in zip(h, x))

def general(g, s):
    return s == ('0', '0', '0') or covers(g, s)

for i, (x, positive) in enumerate(data, 1):
    V = [h for h in V if covers(h, x) == positive]
    S = [h for h in V if not any(
        k != h and general(h, k) for k in V
    )]
    G = [h for h in V if not any(
        k != h and general(k, h) for k in V
    )]
    print(f"Step {i}: S = {S}")
    print(f"        G = {G}")
